# Momentum — Productivity OS

A full-featured personal productivity system built with Django and Bootstrap 5.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-5.x-green?style=flat-square&logo=django)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square&logo=bootstrap)

## Demo

[![Momentum Demo](https://img.youtube.com/vi/CqfVI4sWLoQ/maxresdefault.jpg)](https://youtu.be/CqfVI4sWLoQ)

> Click the thumbnail to watch the full demo on YouTube.
> 
## Features

- **One-time Tasks** — Create, edit, delete tasks with difficulty levels and deadlines
- **Habit Tracking** — Log daily habits with streak tracking and multiple completions per day
- **Recurring Tasks** — Daily, weekly, and monthly repeating tasks
- **XP System** — Earn experience points based on task difficulty (Easy→10, Medium→20, Hard→50, Very Hard→100 XP)
- **Streak System** — Track current and best streaks to stay motivated
- **Achievement System** — 12 unlockable achievements across XP, streaks, and task completion
- **Analytics Dashboard** — 5 Chart.js charts showing XP over time, tasks completed, habit logs, category and difficulty distribution
- **Categories** — Organize tasks and habits with color-coded categories
- **Search & Filter** — Filter by status, difficulty, category, and search by title across all task types
- **Authentication** — Register, login, logout with custom styled forms

## Tech Stack

| Layer    | Technology |
|----------|-----------|
| Backend  | Django 5.x |
| Database | PostgreSQL (SQLite for development) |
| Frontend | Bootstrap 5.3 + Chart.js |
| Auth     | Django built-in auth |
| Fonts    | Inter + Space Grotesk |

## Getting Started

### Prerequisites
- Python 3.11+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/mohammadjavadnemati/momentum-productivity
cd momentum-productivity

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your settings

# 5. Run migrations
python manage.py migrate

# 6. Create superuser
python manage.py createsuperuser

# 7. Start the server
python manage.py runserver
```

Visit `http://127.0.0.1:8000`

## Environment Variables

Create a `.env` file in the root directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
```

## Project Structure

```
momentum/
├── task_manager/        # Project settings
│   ├── settings.py
│   └── urls.py
├── tasks/               # Main app
│   ├── models.py        # Task, Habit, RecurringTask, UserProfile, Achievement
│   ├── views.py         # All views
│   ├── forms.py         # ModelForms + FilterForms
│   ├── urls.py          # URL routing
│   ├── achievements.py  # Achievement logic
│   ├── admin.py         # Django admin config
│   └── templates/
│       ├── base.html
│       ├── dashboard.html
│       └── tasks/
│           ├── task_list.html
│           ├── habit_list.html
│           ├── recurring_list.html
│           ├── analytics.html
│           └── achievements.html
├── requirements.txt
├── .env.example
└── manage.py
```

## Screenshots

> Dashboard, Analytics, and Achievements pages coming soon.

## License

MIT
