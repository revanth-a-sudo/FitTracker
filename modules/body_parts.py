"""
Body Parts Activation Module
Rule-based mapping of workouts to body parts
"""

# Dictionary mapping workouts to activated body parts
WORKOUT_BODY_PARTS = {
    "Push-ups": ["Chest", "Triceps", "Shoulders"],
    "Squats": ["Legs", "Glutes", "Core"],
    "Bench Press": ["Chest", "Triceps", "Shoulders"],
    "Bicep Curls": ["Biceps"],
    "Tricep Dips": ["Triceps", "Chest"],
    "Deadlift": ["Back", "Legs", "Glutes", "Core"],
    "Shoulder Press": ["Shoulders", "Triceps"],
    "Lunges": ["Legs", "Glutes"],
    "Plank": ["Core", "Shoulders"],
    "Pull-ups": ["Back", "Biceps"],
    "Leg Press": ["Legs", "Glutes"],
    "Lat Pulldown": ["Back", "Biceps"],
    "Crunches": ["Core"],
    "Burpees": ["Full Body", "Cardio"],
    "Running": ["Legs", "Cardio"],
    "Cycling": ["Legs", "Cardio"],
    "Jump Rope": ["Legs", "Cardio", "Shoulders"]
}

def get_activated_parts(workout_name):
    """
    Get body parts activated by a specific workout
    
    Args:
        workout_name (str): Name of the workout
    
    Returns:
        list: List of body parts activated
    """
    return WORKOUT_BODY_PARTS.get(workout_name, ["Unknown"])

def get_workouts_for_body_part(body_part):
    """
    Get all workouts that activate a specific body part
    
    Args:
        body_part (str): Name of the body part (e.g., "Chest", "Legs")
    
    Returns:
        list: List of workout names
    """
    workouts = []
    for workout, parts in WORKOUT_BODY_PARTS.items():
        if body_part.lower() in [p.lower() for p in parts]:
            workouts.append(workout)
    return workouts

def analyze_workout_session(workout_list):
    """
    Analyze which body parts were trained in a workout session
    
    Args:
        workout_list (list): List of workout names
    
    Returns:
        dict: Body parts and their frequency
    """
    body_parts_count = {}
    
    for workout in workout_list:
        parts = get_activated_parts(workout)
        for part in parts:
            body_parts_count[part] = body_parts_count.get(part, 0) + 1
    
    return body_parts_count

def get_all_body_parts():
    """
    Get list of all unique body parts
    
    Returns:
        list: Sorted list of body parts
    """
    all_parts = set()
    for parts in WORKOUT_BODY_PARTS.values():
        all_parts.update(parts)
    return sorted(list(all_parts))

# Example usage
if __name__ == "__main__":
    # Test individual workout
    workout = "Push-ups"
    parts = get_activated_parts(workout)
    print(f"🏋️ {workout} activates: {', '.join(parts)}")
    
    # Test body part search
    body_part = "Chest"
    workouts = get_workouts_for_body_part(body_part)
    print(f"\n💪 Workouts for {body_part}:")
    for w in workouts:
        print(f"  - {w}")
    
    # Analyze a session
    session = ["Push-ups", "Squats", "Bicep Curls"]
    analysis = analyze_workout_session(session)
    print(f"\n📊 Today's workout targeted:")
    for part, count in analysis.items():
        print(f"  {part}: {count} exercise(s)")
    
    # Show all body parts
    print(f"\n🎯 All body parts: {', '.join(get_all_body_parts())}")
