from .models import Achievement, OneTimeTask, HabitLog, RecurringTaskLog


ACHIEVEMENTS = [
    {
        'key':   'first_task',
        'title': '🎯 First Step',
        'desc':  'Complete your first task',
        'check': lambda user: OneTimeTask.objects.filter(user=user, is_done=True).count() >= 1,
    },
    {
        'key':   'tasks_10',
        'title': '✅ Getting Things Done',
        'desc':  'Complete 10 tasks',
        'check': lambda user: OneTimeTask.objects.filter(user=user, is_done=True).count() >= 10,
    },
    {
        'key':   'tasks_50',
        'title': '🏆 Task Master',
        'desc':  'Complete 50 tasks',
        'check': lambda user: OneTimeTask.objects.filter(user=user, is_done=True).count() >= 50,
    },
    {
        'key':   'hard_task',
        'title': '💪 Hard Worker',
        'desc':  'Complete a hard task',
        'check': lambda user: OneTimeTask.objects.filter(user=user, is_done=True, difficulty='hard').exists(),
    },
    {
        'key':   'very_hard_task',
        'title': '🔥 Beast Mode',
        'desc':  'Complete a very hard task',
        'check': lambda user: OneTimeTask.objects.filter(user=user, is_done=True, difficulty='very_hard').exists(),
    },
    {
        'key':   'streak_3',
        'title': '🔥 On Fire',
        'desc':  '3-day streak',
        'check': lambda user: user.profile.current_streak >= 3,
    },
    {
        'key':   'streak_7',
        'title': '⚡ Week Warrior',
        'desc':  '7-day streak',
        'check': lambda user: user.profile.current_streak >= 7,
    },
    {
        'key':   'streak_30',
        'title': '🌟 Unstoppable',
        'desc':  '30-day streak',
        'check': lambda user: user.profile.current_streak >= 30,
    },
    {
        'key':   'xp_100',
        'title': '⚡ XP Hunter',
        'desc':  'Earn 100 XP',
        'check': lambda user: user.profile.total_xp >= 100,
    },
    {
        'key':   'xp_1000',
        'title': '💎 XP Legend',
        'desc':  'Earn 1000 XP',
        'check': lambda user: user.profile.total_xp >= 1000,
    },
    {
        'key':   'first_habit',
        'title': '🌱 Habit Seed',
        'desc':  'Log a habit for the first time',
        'check': lambda user: HabitLog.objects.filter(habit__user=user, completed=True).count() >= 1,
    },
    {
        'key':   'habit_30',
        'title': '🧘 Habit Master',
        'desc':  'Log habits 30 times total',
        'check': lambda user: HabitLog.objects.filter(habit__user=user, completed=True).count() >= 30,
    },
    {
        'key':   'first_habit',
        'title': '🌱 Habit Seed',
        'desc':  'Log a habit for the first time',
        'check': lambda user: HabitLog.objects.filter(habit__user=user).count() >= 1,
    },
    {
        'key':   'habit_30',
        'title': '🧘 Habit Master',
        'desc':  'Log habits 30 times total',
        'check': lambda user: HabitLog.objects.filter(habit__user=user).count() >= 30,
    },
]


def check_achievements(user):
    newly_earned = []
    already_earned = set(Achievement.objects.filter(user=user).values_list('key', flat=True))

    for ach in ACHIEVEMENTS:
        if ach['key'] in already_earned:
            continue
        try:
            if ach['check'](user):
                Achievement.objects.create(
                    user=user,
                    key=ach['key'],
                    title=ach['title'],
                )
                newly_earned.append(ach)
        except Exception:
            pass

    return newly_earned