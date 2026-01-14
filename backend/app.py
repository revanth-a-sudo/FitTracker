"""
Gym Smart Assistant - Backend API
Flask REST API with SQLite database
"""

from flask import Flask, request, jsonify, session
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from datetime import datetime, timedelta
from functools import wraps
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
# Allow CORS from file:// protocol and all localhost origins including port 8000
CORS(app, supports_credentials=True, origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5500", "http://localhost:8000", "http://127.0.0.1:8000", "null"], 
     allow_headers=["Content-Type"], expose_headers=["Content-Type"])

# Database setup
DB_PATH = os.path.join(os.path.dirname(__file__), 'gym_assistant.db')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT,
            age INTEGER,
            weight REAL,
            height REAL,
            gender TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date DATE NOT NULL,
            time TIME NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id),
            UNIQUE(user_id, date)
        )
    ''')
    
    # Workouts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            workout_name TEXT NOT NULL,
            sets INTEGER NOT NULL,
            reps INTEGER NOT NULL,
            date DATE NOT NULL,
            time TIME NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Authentication decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

# ==================== AUTH ROUTES ====================

@app.route('/api/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.json
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('fullName', '')
        
        if not all([username, email, password]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Hash password
        hashed_password = generate_password_hash(password)
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'INSERT INTO users (username, email, password, full_name) VALUES (?, ?, ?, ?)',
                (username, email, hashed_password, full_name)
            )
            conn.commit()
            user_id = cursor.lastrowid
            
            # Set session
            session['user_id'] = user_id
            session['username'] = username
            
            return jsonify({
                'message': 'Registration successful',
                'user': {
                    'id': user_id,
                    'username': username,
                    'email': email,
                    'fullName': full_name
                }
            }), 201
            
        except sqlite3.IntegrityError:
            return jsonify({'error': 'Username or email already exists'}), 409
        finally:
            conn.close()
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json
        username = data.get('username')
        password = data.get('password')
        
        if not all([username, password]):
            return jsonify({'error': 'Missing credentials'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            
            return jsonify({
                'message': 'Login successful',
                'user': {
                    'id': user['id'],
                    'username': user['username'],
                    'email': user['email'],
                    'fullName': user['full_name']
                }
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.clear()
    return jsonify({'message': 'Logout successful'}), 200

@app.route('/api/user', methods=['GET'])
@login_required
def get_user():
    """Get current user info"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return jsonify({
                'id': user['id'],
                'username': user['username'],
                'email': user['email'],
                'fullName': user['full_name'],
                'age': user['age'],
                'weight': user['weight'],
                'height': user['height'],
                'gender': user['gender']
            }), 200
        else:
            return jsonify({'error': 'User not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ATTENDANCE ROUTES ====================

@app.route('/api/attendance/mark', methods=['POST'])
@login_required
def mark_attendance():
    """Mark attendance for today"""
    try:
        user_id = session['user_id']
        now = datetime.now()
        today = now.strftime('%Y-%m-%d')
        current_time = now.strftime('%H:%M:%S')
        
        conn = get_db()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'INSERT INTO attendance (user_id, date, time) VALUES (?, ?, ?)',
                (user_id, today, current_time)
            )
            conn.commit()
            return jsonify({
                'message': 'Attendance marked successfully',
                'date': today,
                'time': current_time
            }), 201
        except sqlite3.IntegrityError:
            return jsonify({'error': 'Attendance already marked for today'}), 409
        finally:
            conn.close()
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/attendance/stats', methods=['GET'])
@login_required
def get_attendance_stats():
    """Get attendance statistics"""
    try:
        user_id = session['user_id']
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Get total days attended
        cursor.execute('SELECT COUNT(*) as total FROM attendance WHERE user_id = ?', (user_id,))
        total_days = cursor.fetchone()['total']
        
        # Get attendance for last 30 days
        thirty_days_ago = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        cursor.execute(
            'SELECT COUNT(*) as attendance_count FROM attendance WHERE user_id = ? AND date >= ?',
            (user_id, thirty_days_ago)
        )
        last_30_days = cursor.fetchone()['attendance_count']
        
        # Calculate percentage (out of 30 days)
        attendance_percentage = round((last_30_days / 30) * 100, 2)
        
        conn.close()
        
        return jsonify({
            'totalDays': total_days,
            'last30Days': last_30_days,
            'attendancePercentage': attendance_percentage,
            'missedDays': 30 - last_30_days
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/attendance/history', methods=['GET'])
@login_required
def get_attendance_history():
    """Get attendance history"""
    try:
        user_id = session['user_id']
        limit = request.args.get('limit', 10, type=int)
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT date, time FROM attendance WHERE user_id = ? ORDER BY date DESC, time DESC LIMIT ?',
            (user_id, limit)
        )
        records = cursor.fetchall()
        conn.close()
        
        history = [{'date': r['date'], 'time': r['time']} for r in records]
        
        return jsonify({'history': history}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== WORKOUT ROUTES ====================

@app.route('/api/workouts/log', methods=['POST'])
@login_required
def log_workout():
    """Log a workout"""
    try:
        data = request.json
        user_id = session['user_id']
        workout_name = data.get('workoutName')
        sets = data.get('sets')
        reps = data.get('reps')
        
        if not all([workout_name, sets, reps]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        now = datetime.now()
        today = now.strftime('%Y-%m-%d')
        current_time = now.strftime('%H:%M:%S')
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute(
            'INSERT INTO workouts (user_id, workout_name, sets, reps, date, time) VALUES (?, ?, ?, ?, ?, ?)',
            (user_id, workout_name, sets, reps, today, current_time)
        )
        conn.commit()
        workout_id = cursor.lastrowid
        conn.close()
        
        return jsonify({
            'message': 'Workout logged successfully',
            'id': workout_id,
            'workoutName': workout_name,
            'sets': sets,
            'reps': reps
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/workouts/history', methods=['GET'])
@login_required
def get_workout_history():
    """Get workout history"""
    try:
        user_id = session['user_id']
        limit = request.args.get('limit', 10, type=int)
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT * FROM workouts WHERE user_id = ? ORDER BY date DESC, time DESC LIMIT ?',
            (user_id, limit)
        )
        records = cursor.fetchall()
        conn.close()
        
        history = [{
            'id': r['id'],
            'workoutName': r['workout_name'],
            'sets': r['sets'],
            'reps': r['reps'],
            'date': r['date'],
            'time': r['time']
        } for r in records]
        
        return jsonify({'history': history}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/workouts/stats', methods=['GET'])
@login_required
def get_workout_stats():
    """Get workout statistics"""
    try:
        user_id = session['user_id']
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Total workouts
        cursor.execute('SELECT COUNT(*) as total FROM workouts WHERE user_id = ?', (user_id,))
        total_workouts = cursor.fetchone()['total']
        
        # Unique exercises
        cursor.execute('SELECT COUNT(DISTINCT workout_name) as unique_count FROM workouts WHERE user_id = ?', (user_id,))
        unique_exercises = cursor.fetchone()['unique_count']
        
        # Most common workout
        cursor.execute('''
            SELECT workout_name, COUNT(*) as workout_count 
            FROM workouts 
            WHERE user_id = ? 
            GROUP BY workout_name 
            ORDER BY workout_count DESC 
            LIMIT 1
        ''', (user_id,))
        most_common = cursor.fetchone()
        most_common_workout = most_common['workout_name'] if most_common else 'None'
        
        conn.close()
        
        return jsonify({
            'totalWorkouts': total_workouts,
            'uniqueExercises': unique_exercises,
            'mostCommonWorkout': most_common_workout
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== DIET PLAN ROUTE ====================

@app.route('/api/diet/calculate', methods=['POST'])
@login_required
def calculate_diet():
    """Calculate personalized diet plan"""
    try:
        data = request.json
        age = data.get('age')
        weight = data.get('weight')
        height = data.get('height')
        gender = data.get('gender', 'male').lower()
        activity_level = data.get('activityLevel', 'moderate')
        goal = data.get('goal', 'maintain')
        
        if not all([age, weight, height]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Calculate BMR using Mifflin-St Jeor Equation
        if gender == 'male':
            bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
        else:
            bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
        
        # Activity multipliers
        activity_multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'active': 1.725,
            'very_active': 1.9
        }
        
        # Calculate TDEE
        tdee = bmr * activity_multipliers.get(activity_level, 1.55)
        
        # Adjust for goal
        if goal == 'weight_loss':
            daily_calories = tdee - 500
        elif goal == 'muscle_gain':
            daily_calories = tdee + 300
        else:
            daily_calories = tdee
        
        # Calculate macros
        protein_g = round(weight * 2.2, 1)  # 2.2g per kg
        fat_g = round((daily_calories * 0.25) / 9, 1)  # 25% of calories
        carbs_g = round((daily_calories - (protein_g * 4) - (fat_g * 9)) / 4, 1)
        
        return jsonify({
            'bmr': round(bmr),
            'dailyCalories': round(daily_calories),
            'macros': {
                'protein': protein_g,
                'carbs': carbs_g,
                'fat': fat_g
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== DASHBOARD ROUTE ====================

@app.route('/api/dashboard', methods=['GET'])
@login_required
def get_dashboard():
    """Get dashboard data"""
    try:
        user_id = session['user_id']
        
        conn = get_db()
        cursor = conn.cursor()
        
        # Attendance stats
        cursor.execute('SELECT COUNT(*) as total FROM attendance WHERE user_id = ?', (user_id,))
        total_attendance = cursor.fetchone()['total']
        
        # Workout stats
        cursor.execute('SELECT COUNT(*) as total FROM workouts WHERE user_id = ?', (user_id,))
        total_workouts = cursor.fetchone()['total']
        
        # Recent workouts
        cursor.execute(
            'SELECT workout_name, sets, reps, date FROM workouts WHERE user_id = ? ORDER BY date DESC LIMIT 5',
            (user_id,)
        )
        recent_workouts = [{'name': r['workout_name'], 'sets': r['sets'], 'reps': r['reps'], 'date': r['date']} 
                          for r in cursor.fetchall()]
        
        conn.close()
        
        return jsonify({
            'totalAttendance': total_attendance,
            'totalWorkouts': total_workouts,
            'recentWorkouts': recent_workouts
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Gym Smart Assistant API is running'}), 200

if __name__ == '__main__':
    print("🏋️ Gym Smart Assistant Backend Starting...")
    print("📍 API running on http://localhost:5000")
    print("🔥 Database initialized at:", DB_PATH)
    app.run(debug=True, port=5000, host='0.0.0.0')
