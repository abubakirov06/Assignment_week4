def calculate_calories_burned(exercise_type, duration_minutes, intensity):
    if exercise_type == "cardio":
        if intensity == "low":
            burn_rate = 8
        elif intensity == "medium":
            burn_rate = 12
        elif intensity == "high":
            burn_rate = 16

    elif exercise_type == "strength":
        if intensity == "low":
            burn_rate = 6
        elif intensity == "medium":
            burn_rate = 9
        elif intensity == "high":
            burn_rate = 12

    elif exercise_type == "flexibility":
        if intensity == "low":
            burn_rate = 3
        elif intensity == "medium":
            burn_rate = 5
        elif intensity == "high":
            burn_rate = 7
    
    return burn_rate * duration_minutes

def calculate_heart_rate_zone(age, resting_hr, exercise_hr):
    max_hr = 220 - age
    heart_rate_reserve = max_hr - resting_hr
    intensity_percentage = ((exercise_hr - resting_hr)/heart_rate_reserve)*100
    return intensity_percentage

def determine_training_zone(intensity_percent):
    if intensity_percent < 50:
        return "Warm-up Zone"
    elif intensity_percent < 60:
        return "Fat Burn Zone"
    elif intensity_percent < 70:
        return "Cardio Zone"
    elif intensity_percent < 85:
        return "Performance Zone"
    else:
        return "Maximum Effort Zone"
    
def calculate_workout_score(calories, duration, zone_multiplier):
    base_score = calories * 0.1 + duration * 2
    if zone_multiplier == "Warm-up Zone":
        multiplier = 0.5
    elif zone_multiplier == "Fat Burn Zone":
        multiplier = 1
    elif zone_multiplier == "Cardio Zone":
        multiplier = 1.2
    elif zone_multiplier == "Performance Zone":
        multiplier = 1.5
    elif zone_multiplier == "Maximum Effort Zone":
        multiplier = 1.8
    return round((base_score * multiplier), 1)

def needs_rest_day(consecutive_days, total_minutes, avg_intensity):
    if consecutive_days >= 6:
        return True
    elif total_minutes > 450 and avg_intensity > 70:
        return True
    elif consecutive_days >= 4 and avg_intensity > 80:
        return True
    else:
        return False

def generate_workout_report(name, exercise_type, duration, intensity, age, resting_hr, exercise_hr, consecutive_days):
    print("========================================")
    print(f"Workout Report for: {name}")
    print(f"----------------------------------------")
    print(f"Exercise Type: {exercise_type}")
    print(f"Duration: {duration} minutes")
    print(f"Intensity Level: {intensity}")
    
    burned_calories = calculate_calories_burned(exercise_type, duration, intensity)
    print(f"Calories Burned: {burned_calories:.0f}")
    print(f"Heart Rate Analysis:")
    print(f"  Age: {age}, Resting HR: {resting_hr}, Exercise HR: {exercise_hr}")
    
    intensity_percent = calculate_heart_rate_zone(age, resting_hr, exercise_hr)
    print(f"  Intensity: {intensity_percent:.1f}%")
    training_zone = determine_training_zone(intensity_percent)
    print(f"  Training Zone: {training_zone}")

    workout_score = calculate_workout_score(burned_calories, duration, training_zone)
    print(f"Workout Score: {workout_score:.1f}")
    print(f"Consecutive Training Days: {consecutive_days}")
    rest_day_recommended = "Yes" if needs_rest_day(consecutive_days, duration, intensity_percent) else "No"
    print(f"Rest Day Recommended: {rest_day_recommended}\n")

print("\n\nFITNESS PERFORMANCE TRACKER")
generate_workout_report(name = "Alex", exercise_type = "cardio", duration = 45, intensity = "high", age = 28, resting_hr = 65, exercise_hr = 155, consecutive_days = 3)
generate_workout_report(name = "Jordan", exercise_type = "strength", duration = 60, intensity = "medium", age = 35, resting_hr = 70, exercise_hr = 140, consecutive_days = 5)
generate_workout_report(name = "Casey", exercise_type = "flexibility", duration = 30, intensity = "low", age = 42, resting_hr = 68, exercise_hr = 95, consecutive_days = 7)




