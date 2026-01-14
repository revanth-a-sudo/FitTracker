"""
Workout Tracker Module
Log and track workouts with sets and reps
"""

import pandas as pd
from datetime import datetime
import os

# File paths
WORKOUTS_FILE = "data/workouts.csv"
WORKOUT_DEFINITIONS_FILE = "data/workout_definitions.csv"

# Predefined list of common gym workouts
PREDEFINED_WORKOUTS = {
    "Push-ups": "Bodyweight",
    "Squats": "Bodyweight",
    "Bench Press": "Weights",
    "Bicep Curls": "Weights",
    "Tricep Dips": "Bodyweight",
    "Deadlift": "Weights",
    "Shoulder Press": "Weights",
    "Lunges": "Bodyweight",
    "Plank": "Bodyweight",
    "Pull-ups": "Bodyweight",
    "Leg Press": "Machine",
    "Lat Pulldown": "Machine",
    "Crunches": "Bodyweight",
    "Burpees": "Bodyweight",
    "Running": "Cardio",
    "Cycling": "Cardio",
    "Jump Rope": "Cardio"
}

def initialize_workout_files():
    """Create workout CSV files if they don't exist"""
    if not os.path.exists("data"):
        os.makedirs("data")
    
    # Create workouts log file
    if not os.path.exists(WORKOUTS_FILE):
        df = pd.DataFrame(columns=["date", "workout_name", "sets", "reps", "user_name"])
        df.to_csv(WORKOUTS_FILE, index=False)
        print(f"✅ Created {WORKOUTS_FILE}")
    
    # Create workout definitions file
    if not os.path.exists(WORKOUT_DEFINITIONS_FILE):
        df = pd.DataFrame(list(PREDEFINED_WORKOUTS.items()), 
                         columns=["workout_name", "type"])
        df.to_csv(WORKOUT_DEFINITIONS_FILE, index=False)
        print(f"✅ Created {WORKOUT_DEFINITIONS_FILE}")

def get_available_workouts():
    """
    Get list of available workouts
    
    Returns:
        list: List of workout names
    """
    initialize_workout_files()
    df = pd.read_csv(WORKOUT_DEFINITIONS_FILE)
    return df['workout_name'].tolist()

def log_workout(workout_name, sets, reps, user_name="User"):
    """
    Log a workout session
    
    Args:
        workout_name (str): Name of the workout
        sets (int): Number of sets performed
        reps (int): Number of reps per set
        user_name (str): Name of the gym member
    
    Returns:
        str: Success message
    """
    initialize_workout_files()
    
    # Validate workout name
    available_workouts = get_available_workouts()
    if workout_name not in available_workouts:
        return f"❌ Invalid workout. Choose from: {', '.join(available_workouts[:5])}..."
    
    # Get current date
    date_str = datetime.now().strftime("%Y-%m-%d")
    
    # Read existing workouts
    df = pd.read_csv(WORKOUTS_FILE)
    
    # Add new workout record
    new_record = pd.DataFrame({
        "date": [date_str],
        "workout_name": [workout_name],
        "sets": [sets],
        "reps": [reps],
        "user_name": [user_name]
    })
    
    df = pd.concat([df, new_record], ignore_index=True)
    df.to_csv(WORKOUTS_FILE, index=False)
    
    return f"✅ Logged: {workout_name} - {sets} sets x {reps} reps on {date_str}"

def get_workout_history(user_name="User", last_n_days=7):
    """
    Get recent workout history
    
    Args:
        user_name (str): Name of the gym member
        last_n_days (int): Number of recent days to show
    
    Returns:
        DataFrame: Recent workout records
    """
    initialize_workout_files()
    
    df = pd.read_csv(WORKOUTS_FILE)
    user_df = df[df['user_name'] == user_name]
    
    # Convert date to datetime for filtering
    user_df['date'] = pd.to_datetime(user_df['date'])
    
    # Get recent workouts
    user_df = user_df.sort_values('date', ascending=False).head(last_n_days * 3)  # Assuming multiple workouts per day
    
    return user_df

def get_workout_summary(user_name="User"):
    """
    Get summary of total workouts done
    
    Args:
        user_name (str): Name of the gym member
    
    Returns:
        dict: Summary statistics
    """
    initialize_workout_files()
    
    df = pd.read_csv(WORKOUTS_FILE)
    user_df = df[df['user_name'] == user_name]
    
    if user_df.empty:
        return {
            "total_workouts": 0,
            "unique_exercises": 0,
            "most_common": "None"
        }
    
    total_workouts = len(user_df)
    unique_exercises = user_df['workout_name'].nunique()
    most_common = user_df['workout_name'].mode()[0] if not user_df.empty else "None"
    
    return {
        "total_workouts": total_workouts,
        "unique_exercises": unique_exercises,
        "most_common_workout": most_common
    }

# Example usage
if __name__ == "__main__":
    # Show available workouts
    print("📋 Available Workouts:")
    for i, workout in enumerate(get_available_workouts(), 1):
        print(f"{i}. {workout}")
    
    # Log a workout
    print("\n" + log_workout("Push-ups", 3, 15, "John"))
    print(log_workout("Squats", 4, 20, "John"))
    
    # Get summary
    summary = get_workout_summary("John")
    print(f"\n💪 Workout Summary:")
    print(f"Total Workouts: {summary['total_workouts']}")
    print(f"Unique Exercises: {summary['unique_exercises']}")
    print(f"Most Common: {summary['most_common_workout']}")
