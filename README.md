<div align="center">

# 🏋️ FitTracker - Gym Smart Assistant

### Full-Stack Fitness Tracking Web Application

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

**A modern web application for tracking gym attendance, logging workouts, and getting personalized fitness recommendations.**

[Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-project-structure) • [API](#-api-endpoints) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

FitTracker helps gym members:
- ✅ **Track daily gym attendance** with personalized user accounts
- 💪 **Log workouts** with sets and reps
- 📊 **View statistics** and progress over time
- 🍽️ **Get personalized diet plans** based on goals and activity level
- 📈 **Dashboard insights** for monitoring fitness journey

## 🎯 Features

### 🔐 User Authentication
- Secure user registration and login
- Password hashing with Werkzeug
- Session-based authentication

### 📅 Attendance Tracking
- Mark daily gym attendance
- View attendance history and statistics
- Track attendance percentage over last 30 days

### 💪 Workout Logger
- Choose from predefined exercises
- Log sets and reps
- View workout history and statistics
- Track most common workouts

### 🍽️ Diet Planning
- Calculate BMR (Basal Metabolic Rate)
- Personalized calorie recommendations
- Macro breakdown (protein, carbs, fats)
- Customizable based on:
  - Age, weight, height, gender
  - Activity level
  - Fitness goals (weight loss, muscle gain, maintenance)

### 📊 Dashboard
- Total attendance and workout count
- Recent workout history
- Quick overview of your fitness journey

## � Screenshots

> **Note:** Add screenshots of your application here for better visibility on GitHub

```
Suggested screenshots:
1. Landing Page
2. Login/Register Page
3. Dashboard Overview
4. Attendance Tracking Page
5. Workout Logger Page
6. Diet Plan Calculator
```


## �🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Running

#### Step 1: Install Backend Dependencies
```bash
cd d:\gym_smart_assistance\backend
pip install -r requirements.txt
```

#### Step 2: Start the Backend Server
```bash
python app.py
```

You should see:
```
🏋️ Gym Smart Assistant Backend Starting...
📍 API running on http://localhost:5000
🔥 Database initialized at: [path]
```

**Keep this terminal window open!**

#### Step 3: Start the Frontend Server
Open a **new terminal** window and run:
```bash
cd d:\gym_smart_assistance\frontend
python -m http.server 3000
```

#### Step 4: Open in Browser
Navigate to: **http://localhost:3000**

### First Time Setup
1. Click **"Get Started"** on the landing page
2. Click **"Create one"** to register a new account
3. Fill in your details:
   - Full Name
   - Username
   - Email
   - Password
4. Click **"Create Account"**
5. Start using FitTracker! 🎉

## 📂 Project Structure

```
gym_smart_assistance/
├── backend/                   # Flask REST API
│   ├── app.py                # Main backend application
│   ├── gym_assistant.db      # SQLite database
│   └── requirements.txt      # Backend dependencies
├── frontend/                  # Web interface
│   ├── index.html            # Landing page
│   ├── css/                  # Stylesheets
│   │   └── styles.css        # Main styles
│   └── js/                   # JavaScript files
│       ├── app.js            # Main application logic
│       └── auth.js           # Authentication handling
├── modules/                   # Original CLI modules
│   ├── attendance.py
│   ├── workout_tracker.py
│   ├── body_parts.py
│   ├── recommendations.py
│   └── diet_planner.py
├── data/                      # CSV data (CLI version)
├── main.py                    # CLI application
└── README.md                  # This file
```

## 💾 Data Storage

### Web Application
Data is stored in an **SQLite database**: `backend/gym_assistant.db`

**Database Tables:**
- **users** - User accounts and profile information
- **attendance** - Attendance records (date, time)
- **workouts** - Workout logs (exercise, sets, reps, date, time)

**Viewing Data:**
- Use [DB Browser for SQLite](https://sqlitebrowser.org/) to view/edit the database
- Database file is portable and can be backed up easily

### CLI Application
The original CLI version uses CSV files in the `data/` folder:
- `attendance.csv`
- `workouts.csv`
- `workout_definitions.csv`

## 🔧 Technologies Used

### Backend
- **Flask** - Python web framework
- **SQLite** - Lightweight database
- **Flask-CORS** - Cross-origin resource sharing
- **Werkzeug** - Password hashing and security

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with modern design (gradients, animations)
- **Vanilla JavaScript** - Application logic (no frameworks)

### Additional
- **Pandas** - Data manipulation (CLI version)
- **Python 3.8+** - Core programming language

## 🎨 Features Overview

### Attendance Page
- One-click attendance marking
- View attendance statistics
- Recent attendance history
- Attendance percentage tracking

### Workouts Page
- Select from predefined exercises
- Input sets and reps
- View workout history
- Track total workouts and unique exercises

### Diet Plan Page
- Input personal metrics
- Select activity level and goals
- Get calculated:
  - BMR (Basal Metabolic Rate)
  - Daily calorie target
  - Macro breakdown (protein, carbs, fats)

### Dashboard
- Overview of total attendance
- Total workouts logged
- Recent workout history
- Quick navigation to all features

## 🐛 Troubleshooting

### Backend won't start
**Problem:** Missing Python packages

**Solution:**
```bash
cd backend
pip install Flask Flask-CORS Werkzeug
python app.py
```

### "Failed to fetch" errors
**Problem:** Backend server is not running

**Solution:**
1. Check if backend terminal is open and running
2. Navigate to `backend/` folder
3. Run `python app.py`
4. Refresh browser

### Port 5000 already in use
**Problem:** Another application is using port 5000

**Solution:**
1. Stop the other application, OR
2. Edit `backend/app.py` line 538 to use a different port (e.g., 5001)
3. Update `frontend/js/app.js` line 2 to match the new port

### Frontend not loading properly
**Problem:** Using file:// protocol instead of HTTP server

**Solution:**
- Always use `python -m http.server 3000` in the frontend folder
- Access via `http://localhost:3000` (not by double-clicking index.html)

## 📊 API Endpoints

### Authentication
- `POST /api/register` - Create new account
- `POST /api/login` - Login user
- `POST /api/logout` - Logout user
- `GET /api/user` - Get current user info

### Attendance
- `POST /api/attendance/mark` - Mark today's attendance
- `GET /api/attendance/stats` - Get attendance statistics
- `GET /api/attendance/history` - Get attendance history

### Workouts
- `POST /api/workouts/log` - Log a workout
- `GET /api/workouts/history` - Get workout history
- `GET /api/workouts/stats` - Get workout statistics

### Diet & Dashboard
- `POST /api/diet/calculate` - Calculate personalized diet plan
- `GET /api/dashboard` - Get dashboard overview
- `GET /api/health` - Health check endpoint

## 🎓 Learning Outcomes

This project demonstrates:
- ✅ Full-stack web development
- ✅ RESTful API design
- ✅ User authentication and sessions
- ✅ Database design with SQLite
- ✅ Frontend-backend integration
- ✅ Modern CSS (gradients, animations, responsive design)
- ✅ Async JavaScript (fetch API, promises)
- ✅ Security best practices (password hashing, CORS)

## 🚀 Future Enhancements

- Add workout progress charts
- Exercise videos/GIFs
- Achievement badges and streaks
- Export reports to PDF
- Mobile app version
- Social features (workout sharing)
- Integration with fitness trackers

## 📝 Notes

- **Security:** Passwords are hashed using Werkzeug's `generate_password_hash`
- **Sessions:** Session-based authentication with secure cookies
- **Database:** Automatically created on first run
- **Data Persistence:** All data survives server restarts
- **CORS:** Configured to allow frontend-backend communication

## 🤝 Contributing

Feel free to:
- Add new exercises
- Improve UI design
- Add new features
- Report bugs
- Suggest enhancements

## 📄 License

Free to use for learning and portfolio purposes!

## 👨‍💻 Author

Created as a full-stack fitness tracking application demonstrating modern web development practices.

---

**Happy Fitness Tracking! 💪🏋️**

For support, check the browser console (F12) for frontend errors and the terminal for backend logs.
