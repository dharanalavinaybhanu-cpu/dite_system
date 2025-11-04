def calculate_bmi(weight, height):
    """Calculate BMI"""
    return weight / ((height / 100) ** 2)


def calculate_calories(age, weight, height, gender, goal):
    """Calculate recommended daily calories based on Mifflin-St Jeor Equation"""
    if gender.lower() == "male":
        calories = 66.5 + (13.75 * weight) + (5.003 * height) - (6.755 * age)
    else:
        calories = 655 + (9.563 * weight) + (1.850 * height) - (4.676 * age)

    # Adjust calories based on goal
    if goal == "weight_loss":
        calories -= 500
    elif goal == "weight_gain":
        calories += 500
    elif goal == "muscle_gain":
        calories += 300

    return round(calories)


def recommend_diet(diet_type, goal):
    """Return sample meal plan"""
    if diet_type == "vegetarian":
        if goal == "weight_loss":
            meals = [
                "Breakfast: Oats with fruits and almonds",
                "Lunch: Brown rice with dal and salad",
                "Snack: Green tea with nuts",
                "Dinner: Vegetable soup with sprouts"
            ]
        elif goal == "weight_gain":
            meals = [
                "Breakfast: Banana shake with peanut butter toast",
                "Lunch: Paneer curry with rice and ghee",
                "Snack: Nuts and yogurt",
                "Dinner: Khichdi with curd"
            ]
        else:
            meals = [
                "Breakfast: Poha or upma with fruits",
                "Lunch: Dal, chapati, vegetables",
                "Snack: Smoothie",
                "Dinner: Rice, paneer, and salad"
            ]
    else:  # Non-vegetarian
        if goal == "weight_loss":
            meals = [
                "Breakfast: Boiled eggs with black coffee",
                "Lunch: Grilled chicken with vegetables",
                "Snack: Apple or nuts",
                "Dinner: Fish curry with soup"
            ]
        elif goal == "weight_gain":
            meals = [
                "Breakfast: Eggs and milkshake",
                "Lunch: Chicken biryani or rice with curry",
                "Snack: Protein shake or boiled eggs",
                "Dinner: Fish or chicken curry with rice"
            ]
        else:
            meals = [
                "Breakfast: Omelette with fruits",
                "Lunch: Chicken with brown rice",
                "Snack: Yogurt or nuts",
                "Dinner: Grilled fish or chicken salad"
            ]

    return meals


def main():
    print("===== Welcome to NutriGuide =====")
    print("Your personalized path to a healthier you 🌱\n")

    # Get user input
    age = int(input("Enter your age: "))
    weight = float(input("Enter your weight (in kg): "))
    height = float(input("Enter your height (in cm): "))
    gender = input("Enter your gender (Male/Female): ").capitalize()

    print("\nSelect your goal:")
    print("1. Weight Loss")
    print("2. Weight Gain")
    print("3. Muscle Gain")
    print("4. General Wellness")
    goal_choice = input("Enter choice (1-4): ")

    goal_map = {
        "1": "weight_loss",
        "2": "weight_gain",
        "3": "muscle_gain",
        "4": "wellness"
    }
    goal = goal_map.get(goal_choice, "wellness")

    print("\nSelect your diet type:")
    print("1. Vegetarian")
    print("2. Non-Vegetarian")
    diet_choice = input("Enter choice (1-2): ")

    diet_type = "vegetarian" if diet_choice == "1" else "non_vegetarian"

    # Calculations
    bmi = calculate_bmi(weight, height)
    calories = calculate_calories(age, weight, height, gender, goal)
    meal_plan = recommend_diet(diet_type, goal)

    # Results
    print("\n===== Your Personalized Diet Plan =====")
    print(f"BMI: {bmi:.2f}")
    print(f"Recommended Daily Calories: {calories} kcal\n")
    print("Sample Meal Plan:")
    for meal in meal_plan:
        print(" - " + meal)

    print("\nStay consistent and healthy! 🌟")


if __name__ == "__main__":
    main()
