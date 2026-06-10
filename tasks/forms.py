from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .models import Category, OneTimeTask, Habit, RecurringTask



class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model  = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'autocomplete': 'off',
            })




class CustomLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                'autocomplete': 'off',
            })



class CategoryForm(forms.ModelForm):
    class Meta:
        model  = Category
        fields = ['name', 'color']
        widgets = {
            'color': forms.TextInput(attrs={'type': 'color'}),
        }


class OneTimeTaskForm(forms.ModelForm):
    class Meta:
        model  = OneTimeTask
        fields = ['title', 'description', 'difficulty', 'category', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)
        self.fields['category'].required = False


class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ['title', 'difficulty', 'category']

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)
        self.fields['category'].required = False


class RecurringTaskForm(forms.ModelForm):
    class Meta:
        model  = RecurringTask
        fields = ['title', 'recurrence', 'difficulty', 'category']

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)
        self.fields['category'].required = False


class TaskFilterForm(forms.Form):
    search = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Search tasks...'}))
    status = forms.ChoiceField(required=False, choices=[
        ('', 'All'),
        ('todo', 'To Do'),
        ('done', 'Done'),
    ])
    difficulty = forms.ChoiceField(required=False, choices=[
        ('', 'All difficulties'),
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
        ('very_hard', 'Very Hard'),
    ])
    category = forms.ModelChoiceField(required=False, queryset=Category.objects.none(), empty_label='All categories')

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)
class HabitFilterForm(forms.Form):
    search     = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Search habits...'}))
    difficulty = forms.ChoiceField(required=False, choices=[
        ('', 'All difficulties'),
        ('easy',      'Easy'),
        ('medium',    'Medium'),
        ('hard',      'Hard'),
        ('very_hard', 'Very Hard'),
    ])
    category = forms.ModelChoiceField(required=False, queryset=Category.objects.none(), empty_label='All categories')
    done_today = forms.ChoiceField(required=False, choices=[
        ('', 'All'),
        ('yes', 'Done today'),
        ('no',  'Not done today'),
    ])

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)

class RecurringFilterForm(forms.Form):
    search     = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Search recurring tasks...'}))
    recurrence = forms.ChoiceField(required=False, choices=[
        ('', 'All'),
        ('daily',   'Daily'),
        ('weekly',  'Weekly'),
        ('monthly', 'Monthly'),
    ])
    difficulty = forms.ChoiceField(required=False, choices=[
        ('', 'All difficulties'),
        ('easy',      'Easy'),
        ('medium',    'Medium'),
        ('hard',      'Hard'),
        ('very_hard', 'Very Hard'),
    ])
    category = forms.ModelChoiceField(required=False, queryset=Category.objects.none(), empty_label='All categories')

    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.filter(user=user)

