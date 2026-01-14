"""
Diet Planner Module
Calculate calorie needs and suggest Indian diet plans
"""

def calculate_bmr(age, weight, height, gender):
    """
    Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation
    
    Args:
        age (int): Age in years
        weight (float): Weight in kg
        height (float): Height in cm
        gender (str): "male" or "female"
    
    Returns:
        float: BMR in calories
    """
    if gender.lower() == "male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:  # female
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
    
    return round(bmr, 2)

def calculate_daily_calories(bmr, activity_level, goal):
    """
    Calculate daily calorie requirement based on activity and goal
    
    Args:
        bmr (float): Basal Metabolic Rate
        activity_level (str): "sedentary", "light", "moderate", "active", "very_active"
        goal (str): "weight_loss", "maintain", "muscle_gain"
    
    Returns:
        float: Daily calorie requirement
    """
    # Activity multipliers
    activity_multipliers = {
        "sedentary": 1.2,      # Little or no exercise
        "light": 1.375,        # Light exercise 1-3 days/week
        "moderate": 1.55,      # Moderate exercise 3-5 days/week
        "active": 1.725,       # Hard exercise 6-7 days/week
        "very_active": 1.9     # Very hard exercise, physical job
    }
    
    # Get activity multiplier
    multiplier = activity_multipliers.get(activity_level.lower(), 1.55)
    
    # Calculate maintenance calories
    maintenance = bmr * multiplier
    
    # Adjust for goal
    if goal.lower() == "weight_loss":
        calories = maintenance - 500  # 500 calorie deficit
    elif goal.lower() == "muscle_gain":
        calories = maintenance + 300  # 300 calorie surplus
    else:  # maintain
        calories = maintenance
    
    return round(calories, 2)

def get_macro_split(calories, goal):
    """
    Calculate macronutrient split
    
    Args:
        calories (float): Daily calorie target
        goal (str): Fitness goal
    
    Returns:
        dict: Protein, carbs, fats in grams
    """
    if goal.lower() == "weight_loss":
        # Higher protein, moderate carbs, lower fat
        protein_pct = 0.35
        carbs_pct = 0.40
        fat_pct = 0.25
    elif goal.lower() == "muscle_gain":
        # High protein, high carbs, moderate fat
        protein_pct = 0.30
        carbs_pct = 0.45
        fat_pct = 0.25
    else:  # maintain
        # Balanced
        protein_pct = 0.30
        carbs_pct = 0.40
        fat_pct = 0.30
    
    # Calculate grams (protein and carbs = 4 cal/g, fat = 9 cal/g)
    protein_g = round((calories * protein_pct) / 4, 1)
    carbs_g = round((calories * carbs_pct) / 4, 1)
    fat_g = round((calories * fat_pct) / 9, 1)
    
    return {
        "protein_g": protein_g,
        "carbs_g": carbs_g,
        "fat_g": fat_g
    }

def get_indian_diet_plan(calories, diet_type="veg"):
    """
    Suggest simple Indian diet plan
    
    Args:
        calories (float): Daily calorie target
        diet_type (str): "veg" or "non_veg"
    
    Returns:
        dict: Meal suggestions
    """
    if diet_type.lower() == "veg":
        if calories < 1800:
            # Lower calorie vegetarian plan
            plan = {
                "breakfast": "2 Idlis + Sambar + 1 cup Green Tea",
                "mid_morning": "1 Fruit (Apple/Banana)",
                "lunch": "2 Rotis + Dal + Sabzi + Salad",
                "evening": "1 cup Sprouts Chaat",
                "dinner": "1 Roti + Paneer Curry + Salad",
                "notes": "Drink 8-10 glasses of water"
            }
        else:
            # Higher calorie vegetarian plan
            plan = {
                "breakfast": "3 Parathas + Curd + 1 glass Milk",
                "mid_morning": "Handful of Nuts + 1 Fruit",
                "lunch": "3 Rotis + Dal + 2 Sabzis + Rice + Curd",
                "evening": "Paneer Sandwich + Green Tea",
                "dinner": "2 Rotis + Rajma/Chole + Salad",
                "notes": "Add protein shake if needed"
            }
    else:  # non_veg
        if calories < 1800:
            # Lower calorie non-veg plan
            plan = {
                "breakfast": "2 Boiled Eggs + 2 Brown Bread + Tea",
                "mid_morning": "1 Fruit",
                "lunch": "2 Rotis + Chicken Curry + Salad",
                "evening": "Boiled Egg Whites (2)",
                "dinner": "Grilled Fish/Chicken + Vegetables",
                "notes": "Focus on lean proteins"
            }
        else:
            # Higher calorie non-veg plan
            plan = {
                "breakfast": "3 Eggs Omelette + 3 Brown Bread + Milk",
                "mid_morning": "Protein Shake + Banana",
                "lunch": "3 Rotis + Chicken/Mutton + Rice + Dal",
                "evening": "Chicken Sandwich + Fruit",
                "dinner": "2 Rotis + Fish Curry + Salad",
                "notes": "Include variety of proteins"
            }
    
    return plan

def get_complete_diet_plan(age, weight, height, gender, activity_level, goal, diet_type="veg"):
    """
    Get complete diet plan with calculations
    
    Args:
        age (int): Age in years
        weight (float): Weight in kg
        height (float): Height in cm
        gender (str): "male" or "female"
        activity_level (str): Activity level
        goal (str): Fitness goal
        diet_type (str): "veg" or "non_veg"
    
    Returns:
        dict: Complete diet plan
    """
    # Calculate BMR
    bmr = calculate_bmr(age, weight, height, gender)
    
    # Calculate daily calories
    calories = calculate_daily_calories(bmr, activity_level, goal)
    
    # Get macros
    macros = get_macro_split(calories, goal)
    
    # Get meal plan
    meal_plan = get_indian_diet_plan(calories, diet_type)
    
    return {
        "bmr": bmr,
        "daily_calories": calories,
        "macros": macros,
        "meal_plan": meal_plan,
        "goal": goal
    }

# Example usage
if __name__ == "__main__":
    # Example: 25 year old male, 70kg, 175cm, moderate activity, muscle gain
    plan = get_complete_diet_plan(
        age=25,
        weight=70,
        height=175,
        gender="male",
        activity_level="moderate",
        goal="muscle_gain",
        diet_type="veg"
    )
    
    print("🍽️ DIET PLAN")
    print(f"\n📊 Calculations:")
    print(f"BMR: {plan['bmr']} calories")
    print(f"Daily Calories: {plan['daily_calories']} calories")
    print(f"\n💪 Macros:")
    print(f"Protein: {plan['macros']['protein_g']}g")
    print(f"Carbs: {plan['macros']['carbs_g']}g")
    print(f"Fats: {plan['macros']['fat_g']}g")
    print(f"\n🍛 Meal Plan:")
    for meal, food in plan['meal_plan'].items():
        print(f"{meal.title()}: {food}")
