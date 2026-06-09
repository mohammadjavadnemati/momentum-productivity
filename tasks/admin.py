from django.contrib import admin
from .models import (
    Category, UserProfile,
    Habit, HabitLog,
    OneTimeTask,
    RecurringTask, RecurringTaskLog,
    Achievement,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ['name', 'user', 'color']
    list_filter   = ['user']
    search_fields = ['name']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display  = ['user', 'total_xp', 'current_streak', 'best_streak', 'last_active_date']
    search_fields = ['user__username']


class HabitLogInline(admin.TabularInline):
    model  = HabitLog
    extra  = 0
    fields = ['date', 'completed']

@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display  = ['title', 'user', 'category', 'xp_reward', 'is_active']
    list_filter   = ['is_active', 'category']
    search_fields = ['title']
    inlines       = [HabitLogInline]


@admin.register(HabitLog)
class HabitLogAdmin(admin.ModelAdmin):
    list_display  = ['habit', 'date', 'completed']
    list_filter   = ['completed', 'date']


@admin.register(OneTimeTask)
class OneTimeTaskAdmin(admin.ModelAdmin):
    list_display  = ['title', 'user', 'category', 'difficulty', 'xp_reward', 'is_done', 'due_date']
    list_filter   = ['is_done', 'difficulty', 'category']
    search_fields = ['title']


class RecurringTaskLogInline(admin.TabularInline):
    model  = RecurringTaskLog
    extra  = 0
    fields = ['period_date', 'completed', 'completed_at']

@admin.register(RecurringTask)
class RecurringTaskAdmin(admin.ModelAdmin):
    list_display  = ['title', 'user', 'category', 'recurrence', 'difficulty', 'xp_reward', 'is_active']
    list_filter   = ['recurrence', 'difficulty', 'is_active']
    search_fields = ['title']
    inlines       = [RecurringTaskLogInline]


@admin.register(RecurringTaskLog)
class RecurringTaskLogAdmin(admin.ModelAdmin):
    list_display  = ['task', 'period_date', 'completed', 'completed_at']
    list_filter   = ['completed']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display  = ['user', 'key', 'title', 'earned_at']
    search_fields = ['user__username', 'key']