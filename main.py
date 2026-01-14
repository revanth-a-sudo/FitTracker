"""
Gym Attendance & Fitness Recommendation System
Main CLI Application

A beginner-friendly system to track gym attendance, log workouts,
and get personalized recommendations.
"""

import sys
import os

# Add modules to path
sys.path.insert(0, os.path.dirname(__file__))

from modules.attendance import mark_attendance, get_attendance_stats, view_attendance_history
from modules.workout_tracker import log_workout, get_available_workouts, get_workout_summary, get_workout_history
from modules.body_parts import get_activated_parts, analyze_workout_session
from modules.recommendations import get_smart_recommendations
from modules.diet_planner import get_complete_diet_plan

def print_header():
    """Print application header"""
    print("\n" + "="*60)
    print("🏋️  GYM ATTENDANCE & FITNESS RECOMMENDATION SYSTEM  🏋️")
    print("="*60)

def print_menu():
    """Display main menu"""
    print("\n📋 MAIN MENU:")
    print("1. 📅 Mark Attendance")
    print("2. 💪 Log Workout")
    print("3. 📊 View My Stats")
    print("4. 🎯 Get Workout Recommendations")
    print("5. 🍽️  Get Diet Plan")
    print("6. 🔍 View Recent Activity")
    print("7. ❌ Exit")
    print("-" * 60)

def mark_attendance_menu(user_name):
    """Handle attendance marking"""
    print("\n📅 MARK ATTENDANCE")
    print("-" * 60)
    result = mark_attendance(user_name)
    print(result)

def log_workout_menu(user_name):
    """Handle workout logging"""
    print("\n💪 LOG WORKOUT")
    print("-" * 60)
    
    # Show available workouts
    workouts = get_available_workouts()
    print("\nAvailable Workouts:")
    for i, workout in enumerate(workouts, 1):
        print(f"{i}. {workout}")
    
    # Get user input
    try:
        choice = int(input("\nSelect workout number (or 0 to cancel): "))
        if choice == 0:
            return
        
        if 1 <= choice <= len(workouts):
            workout_name = workouts[choice - 1]
            
            # Show body parts activated
            parts = get_activated_parts(workout_name)
            print(f"\n🎯 This workout activates: {', '.join(parts)}")
            
            # Get sets and reps
            sets = int(input("Enter number of sets: "))
            reps = int(input("Enter number of reps per set: "))
            
            # Log the workout
            result = log_workout(workout_name, sets, reps, user_name)
            print(f"\n{result}")
        else:
            print("❌ Invalid choice!")
    except ValueError:
        print("❌ Please enter a valid number!")

def view_stats_menu(user_name):
    """Display user statistics"""
    print("\n📊 YOUR STATISTICS")
    print("-" * 60)
    
    # Attendance stats
    att_stats = get_attendance_stats(user_name)
    print("\n📅 Attendance:")
    print(f"  Days Attended: {att_stats['total_days_attended']}")
    print(f"  Missed Days: {att_stats['missed_days']}")
    print(f"  Attendance %: {att_stats['attendance_percentage']}%")
    
    # Workout stats
    workout_stats = get_workout_summary(user_name)
    print("\n💪 Workouts:")
    print(f"  Total Workouts Logged: {workout_stats['total_workouts']}")
    print(f"  Unique Exercises: {workout_stats['unique_exercises']}")
    print(f"  Most Common: {workout_stats['most_common_workout']}")

def get_recommendations_menu(user_name):
    """Get workout recommendations"""
    print("\n🎯 WORKOUT RECOMMENDATIONS")
    print("-" * 60)
    
    # Ask for goal
    print("\nWhat is your fitness goal?")
    print("1. Weight Loss")
    print("2. Muscle Gain")
    print("3. Balanced/Maintenance")
    
    try:
        goal_choice = int(input("\nSelect goal (1-3): "))
        goals = {1: "weight_loss", 2: "muscle_gain", 3: "balanced"}
        goal = goals.get(goal_choice, "balanced")
        
        # Get recommendations
        recs = get_smart_recommendations(user_name, goal)
        
        print(f"\n✨ {recs['message']}")
        
        if recs['untrained_parts']:
            print(f"\n🎯 Focus on these body parts: {', '.join(recs['untrained_parts'])}")
        
        print("\n📋 Recommended Workouts:")
        for i, workout in enumerate(recs['recommended_workouts'], 1):
            parts = get_activated_parts(workout)
            print(f"  {i}. {workout} → {', '.join(parts)}")
    
    except ValueError:
        print("❌ Invalid input!")

def get_diet_plan_menu():
    """Get personalized diet plan"""
    print("\n🍽️  DIET PLAN CALCULATOR")
    print("-" * 60)
    
    try:
        # Get user details
        age = int(input("\nEnter your age (years): "))
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (cm): "))
        
        print("\nGender:")
        print("1. Male")
        print("2. Female")
        gender_choice = int(input("Select (1-2): "))
        gender = "male" if gender_choice == 1 else "female"
        
        print("\nActivity Level:")
        print("1. Sedentary (little or no exercise)")
        print("2. Light (exercise 1-3 days/week)")
        print("3. Moderate (exercise 3-5 days/week)")
        print("4. Active (exercise 6-7 days/week)")
        print("5. Very Active (hard exercise daily)")
        activity_choice = int(input("Select (1-5): "))
        activities = {1: "sedentary", 2: "light", 3: "moderate", 4: "active", 5: "very_active"}
        activity = activities.get(activity_choice, "moderate")
        
        print("\nFitness Goal:")
        print("1. Weight Loss")
        print("2. Muscle Gain")
        print("3. Maintain Weight")
        goal_choice = int(input("Select (1-3): "))
        goals = {1: "weight_loss", 2: "muscle_gain", 3: "maintain"}
        goal = goals.get(goal_choice, "maintain")
        
        print("\nDiet Preference:")
        print("1. Vegetarian")
        print("2. Non-Vegetarian")
        diet_choice = int(input("Select (1-2): "))
        diet_type = "veg" if diet_choice == 1 else "non_veg"
        
        # Calculate diet plan
        plan = get_complete_diet_plan(age, weight, height, gender, activity, goal, diet_type)
        
        # Display results
        print("\n" + "="*60)
        print("📊 YOUR PERSONALIZED DIET PLAN")
        print("="*60)
        
        print(f"\n🔥 Basal Metabolic Rate (BMR): {plan['bmr']} calories/day")
        print(f"🎯 Target Daily Calories: {plan['daily_calories']} calories")
        
        print(f"\n💪 Macronutrient Breakdown:")
        print(f"  Protein: {plan['macros']['protein_g']}g")
        print(f"  Carbs: {plan['macros']['carbs_g']}g")
        print(f"  Fats: {plan['macros']['fat_g']}g")
        
        print(f"\n🍛 Sample Indian Meal Plan:")
        for meal, food in plan['meal_plan'].items():
            if meal != 'notes':
                print(f"  {meal.replace('_', ' ').title()}: {food}")
        
        print(f"\n💡 Note: {plan['meal_plan']['notes']}")
        
    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

def view_activity_menu(user_name):
    """View recent activity"""
    print("\n🔍 RECENT ACTIVITY")
    print("-" * 60)
    
    # Recent attendance
    print("\n📅 Recent Attendance:")
    att_history = view_attendance_history(user_name, 7)
    if not att_history.empty:
        for _, row in att_history.iterrows():
            print(f"  {row['date']} at {row['time']}")
    else:
        print("  No attendance records found")
    
    # Recent workouts
    print("\n💪 Recent Workouts:")
    workout_history = get_workout_history(user_name, 7)
    if not workout_history.empty:
        for _, row in workout_history.iterrows():
            parts = get_activated_parts(row['workout_name'])
            print(f"  {row['date']}: {row['workout_name']} - {row['sets']}x{row['reps']} → {', '.join(parts)}")
    else:
        print("  No workout records found")

def main():
    """Main application loop"""
    print_header()
    
    # Get user name
    user_name = input("\n👤 Enter your name: ").strip()
    if not user_name:
        user_name = "User"
    
    print(f"\nWelcome, {user_name}! 👋")
    
    # Main loop
    while True:
        print_menu()
        
        try:
            choice = input("Select an option (1-7): ").strip()
            
            if choice == "1":
                mark_attendance_menu(user_name)
            elif choice == "2":
                log_workout_menu(user_name)
            elif choice == "3":
                view_stats_menu(user_name)
            elif choice == "4":
                get_recommendations_menu(user_name)
            elif choice == "5":
                get_diet_plan_menu()
            elif choice == "6":
                view_activity_menu(user_name)
            elif choice == "7":
                print("\n👋 Thank you for using Gym Assistant! Stay fit! 💪")
                break
            else:
                print("\n❌ Invalid option! Please select 1-7.")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
