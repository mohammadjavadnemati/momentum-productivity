from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models.signals import post_save
from django.dispatch import receiver


# Create your models here.

class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=7, default='#6366f1')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_xp = models.PositiveIntegerField(default=0)
    current_streak = models.PositiveIntegerField(default=0)
    best_streak = models.PositiveIntegerField(default=0)
    last_active_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f'{self.user.username} — {self.total_xp} XP'

    def add_xp(self, amount):
        self.total_xp += amount
        self.save()

    def update_streak(self):
        today = timezone.now().date()
        if self.last_active_date == today:
            return
        if self.last_active_date == today - timezone.timedelta(days=1):
            self.current_streak += 1
        else:
            self.current_streak = 1
        if self.current_streak > self.best_streak:
            self.best_streak = self.current_streak
        self.last_active_date = today
        self.save()
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()


class Habit(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy (+10 XP)'),
        ('medium', 'Medium (+20 XP)'),
        ('hard', 'Hard (+50 XP)'),
        ('very_hard', 'Very Hard (+100 XP)'),
    ]

    XP_MAP = {'easy': 10, 'medium': 20, 'hard': 50, 'very_hard': 100}
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='habits')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='habits')
    title = models.CharField(max_length=200)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    xp_reward = models.PositiveIntegerField(editable=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.xp_reward = self.XP_MAP.get(self.difficulty, 10)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def times_today(self):
        today = timezone.now().date()
        return self.logs.filter(date=today).count()

    def is_done_today(self):
        return self.times_today() > 0

    def current_streak(self):
        streak = 0
        day = timezone.now().date()
        while self.logs.filter(date=day).exists():
            streak += 1
            day -= timezone.timedelta(days=1)
        return streak
    class Meta:
        ordering = ['title']

class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField(default=timezone.now)
    completed = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f'{self.habit.title} — {self.date} — {"done" if self.completed else "missed"}'



class OneTimeTask(models.Model):

    DIFFICULTY_CHOICES = [
        ('easy', 'Easy (+10 XP)'),
        ('medium', 'Medium (+20 XP)'),
        ('hard', 'Hard (+50 XP)'),
        ('very_hard', 'Very Hard (+100 XP)'),
    ]

    XP_MAP = {'easy': 10, 'medium': 20, 'hard': 50, 'very_hard': 100}

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='one_time_tasks')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='one_time_tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    xp_reward = models.PositiveIntegerField(default=20)
    due_date = models.DateField(null=True, blank=True)
    is_done = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.xp_reward = self.XP_MAP.get(self.difficulty, 20)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['is_done', 'due_date', '-created_at']

class RecurringTask(models.Model):

    RECURRENCE_CHOICES = [
        ('daily','Daily'),
        ('weekly','Weekly'),
        ('monthly','Monthly'),
    ]

    DIFFICULTY_CHOICES = OneTimeTask.DIFFICULTY_CHOICES
    XP_MAP = OneTimeTask.XP_MAP

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recurring_tasks')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='recurring_tasks')
    title = models.CharField(max_length=200)
    recurrence = models.CharField(max_length=10, choices=RECURRENCE_CHOICES, default='daily')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    xp_reward = models.PositiveIntegerField(default=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.xp_reward = self.XP_MAP.get(self.difficulty, 20)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'[{self.recurrence}] {self.title}'

    def is_done_this_period(self):
        period_date = self._current_period_date()
        return self.logs.filter(period_date=period_date, completed=True).exists()

    def _current_period_date(self):
        today = timezone.now().date()
        if self.recurrence == 'daily':
            return today
        elif self.recurrence == 'weekly':
            return today - timezone.timedelta(days=today.weekday())
        else:
            return today.replace(day=1)

    class Meta:
        ordering = ['recurrence', 'title']

class RecurringTaskLog(models.Model):
    task = models.ForeignKey(RecurringTask, on_delete=models.CASCADE, related_name='logs')
    period_date = models.DateField()
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ['task', 'period_date']
        ordering = ['-period_date']

    def __str__(self):
        return f'{self.task.title} — {self.period_date}'


class Achievement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='achievements')
    key = models.CharField(max_length=50)
    title = models.CharField(max_length=200)
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'key']

    def __str__(self):
        return f'{self.user.username} — {self.title}'