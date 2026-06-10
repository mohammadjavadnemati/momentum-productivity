from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, OneTimeTaskForm, HabitForm, RecurringTaskForm, CategoryForm, TaskFilterForm, HabitFilterForm, RecurringFilterForm
from .models import OneTimeTask, Habit, HabitLog, RecurringTask, RecurringTaskLog, Category
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .achievements import check_achievements

# Create your views here.

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('dashboard')

    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return redirect('dashboard')  # اگه GET بود برگرده داشبورد


@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')



@login_required
def task_list(request):
    tasks      = OneTimeTask.objects.filter(user=request.user)
    filter_form = TaskFilterForm(request.user, request.GET)

    if filter_form.is_valid():
        search     = filter_form.cleaned_data.get('search')
        status     = filter_form.cleaned_data.get('status')
        difficulty = filter_form.cleaned_data.get('difficulty')
        category   = filter_form.cleaned_data.get('category')

        if search:
            tasks = tasks.filter(title__icontains=search)
        if status == 'done':
            tasks = tasks.filter(is_done=True)
        elif status == 'todo':
            tasks = tasks.filter(is_done=False)
        if difficulty:
            tasks = tasks.filter(difficulty=difficulty)
        if category:
            tasks = tasks.filter(category=category)

    return render(request, 'tasks/task_list.html', {
        'tasks':       tasks,
        'filter_form': filter_form,
    })

@login_required
def task_create(request):
    form = OneTimeTaskForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, f'Task "{task.title}" created!')
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create Task'})


@login_required
def task_update(request, pk):
    task = get_object_or_404(OneTimeTask, pk=pk, user=request.user)
    form = OneTimeTaskForm(request.user, request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Task updated!')
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Edit Task'})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(OneTimeTask, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('task_list')
    return render(request, 'tasks/confirm_delete.html', {'object': task, 'type': 'Task'})


@login_required
def task_toggle(request, pk):
    task = get_object_or_404(OneTimeTask, pk=pk, user=request.user)
    if request.method == 'POST':
        task.is_done = not task.is_done
        task.completed_at = timezone.now() if task.is_done else None
        task.save()

        if task.is_done:
            profile = request.user.profile
            profile.add_xp(task.xp_reward)
            profile.update_streak()
            new_achievements = check_achievements(request.user)
            for ach in new_achievements:
                messages.success(request, f'🏆 Achievement unlocked: {ach["title"]}!')
            messages.success(request, f'+{task.xp_reward} XP earned! 🎉')

    return redirect('task_list')



@login_required
def habit_list(request):
    habits      = Habit.objects.filter(user=request.user, is_active=True)
    filter_form = HabitFilterForm(request.user, request.GET)

    if filter_form.is_valid():
        search     = filter_form.cleaned_data.get('search')
        difficulty = filter_form.cleaned_data.get('difficulty')
        category   = filter_form.cleaned_data.get('category')
        done_today = filter_form.cleaned_data.get('done_today')

        if search:
            habits = habits.filter(title__icontains=search)
        if difficulty:
            habits = habits.filter(difficulty=difficulty)
        if category:
            habits = habits.filter(category=category)
        if done_today == 'yes':
            from django.utils import timezone
            today = timezone.now().date()
            habits = habits.filter(logs__date=today, logs__completed=True)
        elif done_today == 'no':
            from django.utils import timezone
            today = timezone.now().date()
            habits = habits.exclude(logs__date=today, logs__completed=True)

    return render(request, 'tasks/habit_list.html', {
        'habits':      habits,
        'filter_form': filter_form,
    })



@login_required
def habit_create(request):
    form = HabitForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        habit = form.save(commit=False)
        habit.user = request.user
        habit.save()
        messages.success(request, f'Habit "{habit.title}" created!')
        return redirect('habit_list')
    return render(request, 'tasks/habit_form.html', {'form': form, 'action': 'Create Habit'})


@login_required
def habit_update(request, pk):
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    form  = HabitForm(request.user, request.POST or None, instance=habit)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Habit updated!')
        return redirect('habit_list')
    return render(request, 'tasks/habit_form.html', {'form': form, 'action': 'Edit Habit'})


@login_required
def habit_delete(request, pk):
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    if request.method == 'POST':
        habit.is_active = False   # soft delete
        habit.save()
        messages.success(request, 'Habit removed.')
        return redirect('habit_list')
    return render(request, 'tasks/confirm_delete.html', {'object': habit, 'type': 'Habit'})


@login_required
def habit_log_toggle(request, pk):
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    if request.method == 'POST':
        HabitLog.objects.create(habit=habit, date=timezone.now().date(), completed=True)

        request.user.profile.add_xp(habit.xp_reward)
        request.user.profile.update_streak()

        new_achievements = check_achievements(request.user)
        for ach in new_achievements:
            messages.success(request, f'🏆 Achievement unlocked: {ach["title"]}!')
        messages.success(request, f'+{habit.xp_reward} XP earned! 🔥')

    return redirect('habit_list')



@login_required
def recurring_list(request):
    tasks       = RecurringTask.objects.filter(user=request.user, is_active=True)
    filter_form = RecurringFilterForm(request.user, request.GET)

    if filter_form.is_valid():
        search     = filter_form.cleaned_data.get('search')
        recurrence = filter_form.cleaned_data.get('recurrence')
        difficulty = filter_form.cleaned_data.get('difficulty')
        category   = filter_form.cleaned_data.get('category')

        if search:
            tasks = tasks.filter(title__icontains=search)
        if recurrence:
            tasks = tasks.filter(recurrence=recurrence)
        if difficulty:
            tasks = tasks.filter(difficulty=difficulty)
        if category:
            tasks = tasks.filter(category=category)

    return render(request, 'tasks/recurring_list.html', {
        'tasks':       tasks,
        'filter_form': filter_form,
    })


@login_required
def recurring_create(request):
    form = RecurringTaskForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, f'Recurring task "{task.title}" created!')
        return redirect('recurring_list')
    return render(request, 'tasks/recurring_form.html', {'form': form, 'action': 'Create Recurring Task'})


@login_required
def recurring_update(request, pk):
    task = get_object_or_404(RecurringTask, pk=pk, user=request.user)
    form = RecurringTaskForm(request.user, request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Recurring task updated!')
        return redirect('recurring_list')
    return render(request, 'tasks/recurring_form.html', {'form': form, 'action': 'Edit Recurring Task'})


@login_required
def recurring_delete(request, pk):
    task = get_object_or_404(RecurringTask, pk=pk, user=request.user)
    if request.method == 'POST':
        task.is_active = False
        task.save()
        messages.success(request, 'Recurring task removed.')
        return redirect('recurring_list')
    return render(request, 'tasks/confirm_delete.html', {'object': task, 'type': 'Recurring Task'})


@login_required
def recurring_toggle(request, pk):
    task = get_object_or_404(RecurringTask, pk=pk, user=request.user)
    if request.method == 'POST':
        period_date = task._current_period_date()
        log, created = RecurringTaskLog.objects.get_or_create(task=task, period_date=period_date)
        log.completed = not log.completed
        log.completed_at = timezone.now() if log.completed else None
        log.save()

        if log.completed:
            request.user.profile.add_xp(task.xp_reward)
            request.user.profile.update_streak()
            new_achievements = check_achievements(request.user)
            for ach in new_achievements:
                messages.success(request, f'🏆 Achievement unlocked: {ach["title"]}!')
            messages.success(request, f'+{task.xp_reward} XP earned!')

    return redirect('recurring_list')
@login_required
def category_list(request):
    categories = Category.objects.filter(user=request.user)
    return render(request, 'tasks/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        category = form.save(commit=False)
        category.user = request.user
        category.save()
        messages.success(request, f'Category "{category.name}" created!')
        return redirect('category_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Create Category'})


@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category updated!')
        return redirect('category_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'action': 'Edit Category'})


@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted.')
        return redirect('category_list')
    return render(request, 'tasks/confirm_delete.html', {'object': category, 'type': 'Category'})
