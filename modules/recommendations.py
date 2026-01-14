"""
Workout Recommendations Module
Simple rule-based workout recommendations
"""

import pandas as pd
from datetime import datetime, timedelta
from modules.body_parts import get_workouts_for_body_part, get_all_body_parts, WORKOUT_BODY_PARTS
import os

WORKOUTS_FILE = "data/workouts.csv"

def get_untrained_body_parts(user_name="User", days=2):
    """
    Find body parts not trained in the last N days
    
    Args:
        user_name (str): Name of the gym member
        days (int): Number of days to look back
    
    Returns:
        list: Body parts that haven't been trained
    """
    if not os.path.exists(WORKOUTS_FILE):
        return get_all_body_parts()
    
    df = pd.read_csv(WORKOUTS_FILE)
    user_df = df[df['user_name'] == user_name]
    
    if user_df.empty:
        return get_all_body_parts()
    
    # Get recent workouts
    user_df['date'] = pd.to_datetime(user_df['date'])
    cutoff_date = datetime.now() - timedelta(days=days)
    recent_df = user_df[user_df['date'] >= cutoff_date]
    
    # Get body parts trained recently
    trained_parts = set()
    for workout in recent_df['workout_name']:
        parts = WORKOUT_BODY_PARTS.get(workout, [])
        trained_parts.update(parts)
    
    # Find untrained parts
    all_parts = set(get_all_body_parts())
    untrained = list(all_parts - trained_parts)
    
    return untrained

def recommend_by_goal(goal):
    """
    Recommend workouts based on fitness goal
    
    Args:
        goal (str): "weight_loss" or "muscle_gain"
    
    Returns:
        list: Recommended workouts
    """
    if goal.lower() == "weight_loss":
        # Focus on cardio and full body exercises
        recommendations = [
            "Running",
            "Burpees",
            "Jump Rope",
            "Cycling",
            "Squats",
            "Push-ups"
        ]
    elif goal.lower() == "muscle_gain":
        # Focus on strength training
        recommendations = [
            "Bench Press",
            "Deadlift",
            "Squats",
            "Shoulder Press",
            "Bicep Curls",
            "Pull-ups"
        ]
    else:
        # Balanced approach
        recommendations = [
            "Push-ups",
            "Squats",
            "Plank",
            "Bicep Curls",
            "Running"
        ]
    
    return recommendations

def recommend_by_body_part(user_name="User"):
    """
    Recommend workouts based on untrained body parts
    
    Args:
        user_name (str): Name of the gym member
    
    Returns:
        dict: Recommendations with reasoning
    """
    untrained = get_untrained_body_parts(user_name)
    
    if not untrained:
        return {
            "message": "Great job! You've trained all body parts recently.",
            "recommendations": recommend_by_goal("balanced")
        }
    
    # Pick first 2-3 untrained body parts
    target_parts = untrained[:3]
    recommendations = []
    
    for part in target_parts:
        workouts = get_workouts_for_body_part(part)
        if workouts:
            recommendations.append(workouts[0])  # Pick first workout for each part
    
    return {
        "untrained_parts": target_parts,
        "recommendations": recommendations,
        "message": f"Focus on: {', '.join(target_parts)}"
    }

def get_smart_recommendations(user_name="User", goal="balanced"):
    """
    Get smart workout recommendations combining goal and body part analysis
    
    Args:
        user_name (str): Name of the gym member
        goal (str): Fitness goal
    
    Returns:
        dict: Complete recommendations
    """
    # Get goal-based recommendations
    goal_workouts = recommend_by_goal(goal)
    
    # Get body-part based recommendations
    body_part_rec = recommend_by_body_part(user_name)
    
    # Combine recommendations
    combined = list(set(goal_workouts + body_part_rec.get('recommendations', [])))
    
    return {
        "goal": goal,
        "untrained_parts": body_part_rec.get('untrained_parts', []),
        "recommended_workouts": combined[:6],  # Top 6 recommendations
        "message": body_part_rec.get('message', 'Keep up the good work!')
    }

# Example usage
if __name__ == "__main__":
    # Test goal-based recommendations
    print("🎯 Weight Loss Recommendations:")
    for workout in recommend_by_goal("weight_loss"):
        print(f"  - {workout}")
    
    print("\n💪 Muscle Gain Recommendations:")
    for workout in recommend_by_goal("muscle_gain"):
        print(f"  - {workout}")
    
    # Test smart recommendations
    print("\n🧠 Smart Recommendations:")
    recs = get_smart_recommendations("John", "muscle_gain")
    print(f"Goal: {recs['goal']}")
    print(f"Message: {recs['message']}")
    print("Recommended Workouts:")
    for workout in recs['recommended_workouts']:
        print(f"  - {workout}")
