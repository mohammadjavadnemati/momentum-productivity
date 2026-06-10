from django.urls import path
from . import views
from django.views.generic import RedirectView

urlpatterns = [

    path('', RedirectView.as_view(url='/dashboard/')),
    path('accounts/register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # OneTimeTask
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/create/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/edit/', views.task_update, name='task_update'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('tasks/<int:pk>/toggle/', views.task_toggle, name='task_toggle'),

    # Habit
    path('habits/', views.habit_list, name='habit_list'),
    path('habits/create/', views.habit_create, name='habit_create'),
    path('habits/<int:pk>/edit/', views.habit_update, name='habit_update'),
    path('habits/<int:pk>/delete/', views.habit_delete, name='habit_delete'),
    path('habits/<int:pk>/log/', views.habit_log_toggle, name='habit_log_toggle'),

    # RecurringTask
    path('recurring/', views.recurring_list, name='recurring_list'),
    path('recurring/create/', views.recurring_create, name='recurring_create'),
    path('recurring/<int:pk>/edit/', views.recurring_update, name='recurring_update'),
    path('recurring/<int:pk>/delete/', views.recurring_delete, name='recurring_delete'),
    path('recurring/<int:pk>/toggle/', views.recurring_toggle, name='recurring_toggle'),
# Category
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/edit/', views.category_update, name='category_update'),
    path('categories/<int:pk>/delete/',views.category_delete, name='category_delete'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('achievements/', views.achievements_view, name='achievements'),
]

