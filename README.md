# Skill Sphere – Personalized Learning Platform

**Learn · Practice · Grow**

## Project Overview

Skill Sphere is a web-based learning platform developed using Python Flask. It helps learners explore technical courses, watch topic-based video tutorials, monitor their learning progress, and discover courses based on their interests.

The platform provides an organized learning environment with multiple technical subjects and a simple, user-friendly interface.

## Features

- **User Signup and Login:** Simulated user registration and login.
- **100 Technical Courses:** Explore a wide range of technical subjects.
- **Course Navigation:** Browse courses, subcategories, and individual topics.
- **Video Lessons:** Learn through embedded YouTube tutorials.
- **Progress Tracking:** Track completed lessons and learning progress.
- **Course Recommendations:** Get rule-based course suggestions based on preferences and progress.
- **Learner Profile:** View learning statistics and activity.
- **Learning Settings:** Set preferred learning categories and daily learning goals.
- **Search and Filters:** Find courses using search, category filters, and sorting options.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Bootstrap
- JavaScript
- Jinja2
- Browser Local Storage

## Project Structure

```text
Skill-Sphere/
│
├── app.py
├── templates/
├── static/
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bvenkatajahnavi2005-tech/Skill-Sphere.git
```

### 2. Open the project folder

```bash
cd Skill-Sphere
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install Flask

```bash
pip install flask
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Visit:

http://127.0.0.1:5000

## Data Storage

The application uses browser Local Storage for demo learning progress and user preferences. It does not currently use a database or persistent server-side user accounts.

## Recommendation System

The course recommendation feature uses rule-based logic based on learning preferences and course completion status. It does not currently use a trained AI or machine learning model.

## Future Enhancements

- Database integration for persistent user accounts and progress.
- AI/ML-based personalized recommendations.
- Improved learning analytics.
- Verified and expanded video resources.
- Actual learning reminders and notifications.

## Project Goal

To make technical learning more accessible and organized by providing structured courses, video tutorials, progress monitoring, and personalized course discovery.

---

**Skill Sphere – Learn · Practice · Grow**
