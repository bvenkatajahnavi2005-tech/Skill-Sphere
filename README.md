# Skill Sphere — Flask Learning Platform

## Project scope
This starter implementation follows the uploaded project report: Flask routes, Jinja2 templates, Bootstrap UI, a nested Python dictionary for course data, simulated signup/login, course/subcourse/topic navigation, and embedded YouTube tutorials.

The report's current version does not implement persistent accounts, a database, AI recommendations, or progress tracking. Those can be future enhancements.

## Requirements
- Python 3.10+
- Flask
- Internet connection for Bootstrap, Bootstrap Icons, Google Fonts, and YouTube embeds

## Setup (Windows PowerShell)
```powershell
python -m venv venv
.env\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.env\Scripts\Activate.ps1
```

## Project structure
```text
skill_sphere_project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── auth_base.html
│   ├── login.html
│   ├── signup.html
│   ├── sidebar.html
│   ├── dashboard.html
│   ├── courses.html
│   └── play.html
└── static/
    └── css/
        └── style.css
```

## Important notes
- Login and signup are demonstrations only. Submitted details are not stored permanently.
- YouTube video IDs are sample tutorial links. Verify and replace any link if a video becomes unavailable.
- The course dictionary currently includes six sample domains. Add further domains and lessons in `COURSE_DATA` in `app.py` to reach the report's stated 17 course domains.
- Change `app.secret_key` before any public deployment.
