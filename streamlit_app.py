"""
Gym Attendance & Fitness Recommendation System
Streamlit Web Application

A beautiful web interface for the gym management system
"""

import streamlit as st
import sys
import os

# Add modules to path
sys.path.insert(0, os.path.dirname(__file__))

from modules.attendance import mark_attendance, get_attendance_stats, view_attendance_history
from modules.workout_tracker import log_workout, get_available_workouts, get_workout_summary, get_workout_history
from modules.body_parts import get_activated_parts, analyze_workout_session, get_all_body_parts
from modules.recommendations import get_smart_recommendations
from modules.diet_planner import get_complete_diet_plan

# Page configuration
st.set_page_config(
    page_title="Gym Smart Assistant",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #FF6B6B;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'user_name' not in st.session_state:
    st.session_state.user_name = "User"

# Sidebar - User Profile
with st.sidebar:
    st.title("👤 User Profile")
    user_name = st.text_input("Your Name", value=st.session_state.user_name)
    st.session_state.user_name = user_name
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    
    # Get quick stats
    att_stats = get_attendance_stats(user_name)
    workout_stats = get_workout_summary(user_name)
    
    st.metric("Days Attended", att_stats.get('total_days_attended', 0))
    st.metric("Attendance %", f"{att_stats.get('attendance_percentage', 0)}%")
    st.metric("Total Workouts", workout_stats.get('total_workouts', 0))

# Main header
st.title("🏋️ Gym Smart Assistant")
st.markdown("### Your Personal Fitness Companion")

# Create tabs for different features
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📅 Attendance", 
    "💪 Workouts", 
    "📊 Statistics",
    "🎯 Recommendations", 
    "🍽️ Diet Plan"
])

# TAB 1: Attendance
with tab1:
    st.header("📅 Attendance Tracking")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Mark Today's Attendance")
        if st.button("✅ Mark Attendance", key="mark_att"):
            result = mark_attendance(user_name)
            if "✅" in result:
                st.success(result)
            else:
                st.warning(result)
    
    with col2:
        st.subheader("Attendance Statistics")
        stats = get_attendance_stats(user_name)
        
        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Days Attended", stats['total_days_attended'])
        col_b.metric("Missed Days", stats['missed_days'])
        col_c.metric("Attendance %", f"{stats['attendance_percentage']}%")
    
    st.markdown("---")
    st.subheader("📅 Recent Attendance History")
    history = view_attendance_history(user_name, 10)
    if not history.empty:
        st.dataframe(history, use_container_width=True)
    else:
        st.info("No attendance records yet. Mark your first attendance!")

# TAB 2: Workouts
with tab2:
    st.header("💪 Workout Tracker")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Log New Workout")
        
        # Get available workouts
        workouts = get_available_workouts()
        selected_workout = st.selectbox("Select Workout", workouts)
        
        # Show activated body parts
        if selected_workout:
            parts = get_activated_parts(selected_workout)
            st.info(f"🎯 Activates: {', '.join(parts)}")
        
        # Input sets and reps
        col_sets, col_reps = st.columns(2)
        sets = col_sets.number_input("Sets", min_value=1, max_value=10, value=3)
        reps = col_reps.number_input("Reps", min_value=1, max_value=50, value=10)
        
        if st.button("📝 Log Workout", key="log_workout"):
            result = log_workout(selected_workout, sets, reps, user_name)
            st.success(result)
    
    with col2:
        st.subheader("Workout Summary")
        summary = get_workout_summary(user_name)
        
        st.metric("Total Workouts", summary.get('total_workouts', 0))
        st.metric("Unique Exercises", summary.get('unique_exercises', 0))
        st.metric("Most Common", summary.get('most_common_workout', 'None'))
    
    st.markdown("---")
    st.subheader("📋 Recent Workout History")
    workout_hist = get_workout_history(user_name, 10)
    if not workout_hist.empty:
        # Add body parts column
        workout_hist['body_parts'] = workout_hist['workout_name'].apply(
            lambda x: ', '.join(get_activated_parts(x))
        )
        st.dataframe(workout_hist[['date', 'workout_name', 'sets', 'reps', 'body_parts']], 
                    use_container_width=True)
    else:
        st.info("No workouts logged yet. Log your first workout!")

# TAB 3: Statistics
with tab3:
    st.header("📊 Your Fitness Statistics")
    
    # Attendance Stats
    st.subheader("📅 Attendance Overview")
    att_stats = get_attendance_stats(user_name)
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Days", att_stats['total_days_in_period'])
    col2.metric("Days Attended", att_stats['total_days_attended'])
    col3.metric("Missed Days", att_stats['missed_days'])
    col4.metric("Attendance %", f"{att_stats['attendance_percentage']}%")
    
    # Progress bar
    st.progress(att_stats['attendance_percentage'] / 100)
    
    st.markdown("---")
    
    # Workout Stats
    st.subheader("💪 Workout Overview")
    workout_stats = get_workout_summary(user_name)
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Workouts", workout_stats.get('total_workouts', 0))
    col2.metric("Unique Exercises", workout_stats.get('unique_exercises', 0))
    col3.metric("Favorite Exercise", workout_stats.get('most_common_workout', 'None'))
    
    # Recent workouts analysis
    recent_workouts = get_workout_history(user_name, 30)
    if not recent_workouts.empty:
        st.markdown("---")
        st.subheader("🎯 Body Parts Trained (Last 30 Days)")
        
        # Analyze body parts
        workout_names = recent_workouts['workout_name'].tolist()
        body_part_analysis = analyze_workout_session(workout_names)
        
        if body_part_analysis:
            # Create columns for body parts
            cols = st.columns(4)
            for idx, (part, count) in enumerate(body_part_analysis.items()):
                with cols[idx % 4]:
                    st.metric(part, f"{count} workouts")

# TAB 4: Recommendations
with tab4:
    st.header("🎯 Personalized Workout Recommendations")
    
    # Select goal
    st.subheader("Select Your Fitness Goal")
    goal = st.radio(
        "What's your primary goal?",
        ["Weight Loss", "Muscle Gain", "Balanced/Maintenance"],
        horizontal=True
    )
    
    goal_map = {
        "Weight Loss": "weight_loss",
        "Muscle Gain": "muscle_gain",
        "Balanced/Maintenance": "balanced"
    }
    
    selected_goal = goal_map[goal]
    
    if st.button("🎯 Get Recommendations", key="get_recs"):
        recs = get_smart_recommendations(user_name, selected_goal)
        
        st.success(f"✨ {recs['message']}")
        
        if recs['untrained_parts']:
            st.warning(f"💡 Focus on: {', '.join(recs['untrained_parts'])}")
        
        st.markdown("### 📋 Recommended Workouts")
        
        # Display recommendations in cards
        cols = st.columns(2)
        for idx, workout in enumerate(recs['recommended_workouts']):
            with cols[idx % 2]:
                parts = get_activated_parts(workout)
                st.info(f"**{workout}**\n\n🎯 Targets: {', '.join(parts)}")

# TAB 5: Diet Plan
with tab5:
    st.header("🍽️ Personalized Diet Plan")
    
    st.subheader("Enter Your Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age (years)", min_value=15, max_value=100, value=25)
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=70.0)
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0)
    
    with col2:
        gender = st.selectbox("Gender", ["Male", "Female"])
        activity = st.selectbox("Activity Level", [
            "Sedentary (little exercise)",
            "Light (1-3 days/week)",
            "Moderate (3-5 days/week)",
            "Active (6-7 days/week)",
            "Very Active (hard exercise daily)"
        ])
        diet_goal = st.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Maintain Weight"])
        diet_type = st.selectbox("Diet Preference", ["Vegetarian", "Non-Vegetarian"])
    
    # Map selections
    activity_map = {
        "Sedentary (little exercise)": "sedentary",
        "Light (1-3 days/week)": "light",
        "Moderate (3-5 days/week)": "moderate",
        "Active (6-7 days/week)": "active",
        "Very Active (hard exercise daily)": "very_active"
    }
    
    goal_map = {
        "Weight Loss": "weight_loss",
        "Muscle Gain": "muscle_gain",
        "Maintain Weight": "maintain"
    }
    
    if st.button("🍽️ Generate Diet Plan", key="gen_diet"):
        plan = get_complete_diet_plan(
            age=age,
            weight=weight,
            height=height,
            gender=gender.lower(),
            activity_level=activity_map[activity],
            goal=goal_map[diet_goal],
            diet_type="veg" if diet_type == "Vegetarian" else "non_veg"
        )
        
        st.success("✅ Your Personalized Diet Plan is Ready!")
        
        # Display calculations
        st.markdown("### 📊 Calorie Calculations")
        col1, col2 = st.columns(2)
        col1.metric("Basal Metabolic Rate (BMR)", f"{plan['bmr']} cal/day")
        col2.metric("Target Daily Calories", f"{plan['daily_calories']} cal/day")
        
        # Display macros
        st.markdown("### 💪 Macronutrient Breakdown")
        col1, col2, col3 = st.columns(3)
        col1.metric("Protein", f"{plan['macros']['protein_g']}g")
        col2.metric("Carbohydrates", f"{plan['macros']['carbs_g']}g")
        col3.metric("Fats", f"{plan['macros']['fat_g']}g")
        
        # Display meal plan
        st.markdown("### 🍛 Sample Indian Meal Plan")
        meal_plan = plan['meal_plan']
        
        for meal, food in meal_plan.items():
            if meal != 'notes':
                st.markdown(f"**{meal.replace('_', ' ').title()}:** {food}")
        
        st.info(f"💡 {meal_plan['notes']}")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🏋️ Gym Smart Assistant | Built with ❤️ using Streamlit</p>
        <p>Keep pushing your limits! 💪</p>
    </div>
""", unsafe_allow_html=True)
