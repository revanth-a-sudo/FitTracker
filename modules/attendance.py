"""
Attendance Tracking Module
Simple module to track gym attendance using CSV files
"""

import pandas as pd
from datetime import datetime
import os

# File path for attendance data
ATTENDANCE_FILE = "data/attendance.csv"

def initialize_attendance_file():
    """Create attendance CSV file if it doesn't exist"""
    if not os.path.exists("data"):
        os.makedirs("data")
    
    if not os.path.exists(ATTENDANCE_FILE):
        # Create empty DataFrame with columns
        df = pd.DataFrame(columns=["date", "time", "user_name"])
        df.to_csv(ATTENDANCE_FILE, index=False)
        print(f"✅ Created {ATTENDANCE_FILE}")

def mark_attendance(user_name="User"):
    """
    Mark attendance for today
    
    Args:
        user_name (str): Name of the gym member
    
    Returns:
        str: Success message
    """
    initialize_attendance_file()
    
    # Get current date and time
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    # Read existing attendance
    df = pd.read_csv(ATTENDANCE_FILE)
    
    # Check if already marked today
    if date_str in df['date'].values:
        return f"⚠️ Attendance already marked for {date_str}"
    
    # Add new attendance record
    new_record = pd.DataFrame({
        "date": [date_str],
        "time": [time_str],
        "user_name": [user_name]
    })
    
    df = pd.concat([df, new_record], ignore_index=True)
    df.to_csv(ATTENDANCE_FILE, index=False)
    
    return f"✅ Attendance marked for {date_str} at {time_str}"

def get_attendance_stats(user_name="User"):
    """
    Calculate attendance statistics
    
    Args:
        user_name (str): Name of the gym member
    
    Returns:
        dict: Dictionary with attendance statistics
    """
    initialize_attendance_file()
    
    df = pd.read_csv(ATTENDANCE_FILE)
    
    if df.empty:
        return {
            "total_days": 0,
            "attendance_percentage": 0,
            "message": "No attendance records found"
        }
    
    # Filter for specific user
    user_df = df[df['user_name'] == user_name]
    
    # Calculate stats
    total_days_attended = len(user_df)
    
    # Calculate date range (from first attendance to today)
    if total_days_attended > 0:
        first_date = pd.to_datetime(user_df['date'].min())
        today = pd.Timestamp.now()
        total_days_in_period = (today - first_date).days + 1
        
        # Calculate missed days
        missed_days = total_days_in_period - total_days_attended
        
        # Calculate percentage
        attendance_percentage = (total_days_attended / total_days_in_period) * 100
    else:
        missed_days = 0
        attendance_percentage = 0
        total_days_in_period = 0
    
    return {
        "total_days_attended": total_days_attended,
        "total_days_in_period": total_days_in_period,
        "missed_days": missed_days,
        "attendance_percentage": round(attendance_percentage, 2)
    }

def view_attendance_history(user_name="User", last_n_days=7):
    """
    View recent attendance history
    
    Args:
        user_name (str): Name of the gym member
        last_n_days (int): Number of recent days to show
    
    Returns:
        DataFrame: Recent attendance records
    """
    initialize_attendance_file()
    
    df = pd.read_csv(ATTENDANCE_FILE)
    user_df = df[df['user_name'] == user_name]
    
    # Sort by date descending and get last N records
    user_df = user_df.sort_values('date', ascending=False).head(last_n_days)
    
    return user_df

# Example usage
if __name__ == "__main__":
    # Mark attendance
    print(mark_attendance("John"))
    
    # Get stats
    stats = get_attendance_stats("John")
    print(f"\n📊 Attendance Statistics:")
    print(f"Days Attended: {stats['total_days_attended']}")
    print(f"Missed Days: {stats['missed_days']}")
    print(f"Attendance %: {stats['attendance_percentage']}%")
    
    # View history
    print(f"\n📅 Recent Attendance:")
    print(view_attendance_history("John"))
