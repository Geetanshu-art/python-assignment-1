import datetime

print("\nWelcome to the Daily Calorie Tracker!")
print("This tool helps you log your meals and track your daily calorie intake.\n")


meal_names = []
meal_calories = []

num_meals = int(input("How many meals do you want to enter today? "))

for i in range(num_meals):
    print(f"\nMeal {i+1}:")
    meal = input("Enter meal name: ")
    cal = float(input("Enter calories for this meal: "))

    meal_names.append(meal)
    meal_calories.append(cal)

total_cal = sum(meal_calories)
avg_cal = total_cal / len(meal_calories)

daily_limit = float(input("\nEnter your daily calorie limit: "))

print("\n---------------- CALORIE REPORT ----------------")
if total_cal > daily_limit:
    print("⚠ Warning: You have exceeded your daily calorie limit!")
else:
    print("✔ Good job! You are within your daily calorie limit.")

print("\nMeal Name\tCalories")
print("---------------------------------------")

for m, c in zip(meal_names, meal_calories):
    print(f"{m}\t\t{c}")

print("---------------------------------------")
print(f"Total:\t\t{total_cal}")
print(f"Average:\t{avg_cal:.2f}")

save = input("\nDo you want to save this session log? (yes/no): ")

if save.lower() == "yes":
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write("----- Daily Calorie Tracker Log -----\n")
        file.write(f"Timestamp: {datetime.datetime.now()}\n\n")

        for m, c in zip(meal_names, meal_calories):
            file.write(f"{m}: {c} calories\n")

        file.write("\n---------------------------------------\n")
        file.write(f"Total Calories: {total_cal}\n")
        file.write(f"Average per Meal: {avg_cal:.2f}\n")

        if total_cal > daily_limit:
            file.write("Status: Exceeded daily limit ⚠\n")
        else:
            file.write("Status: Within daily limit ✔\n")

    print(f"\nLog saved as {filename}")

print("\nThank you for using the Daily Calorie Tracker!")
