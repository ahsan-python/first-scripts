import json
import os

DATA = "workout_meals.json"


def load_records():
    """Load saved workout and meal records from the JSON file."""
    if os.path.exists(DATA):
        with open(DATA, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}


def save_records(records):
    """Save workout and meal records to the JSON file."""
    with open(DATA, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def add_record(records):
    """Prompt for and add one workout or meal record."""
    while True:
        record_type = input("Enter workout or meal: ").strip().lower()
        if record_type in ("workout", "meal"):
            break
        print('Enter a "workout" or "meal".')

    while True:
        title = input("Enter the title: ").strip()
        if title:
            break
        print("Title cannot be empty.")

    while True:
        try:
            calories = float(input("Enter calories: "))
            if calories <= 0:
                print("Calories should be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a numeric calorie value.")

    records.setdefault(record_type, []).append({
        "title": title,
        "calories": calories,
    })
    save_records(records)
    print("Record saved successfully.")


if __name__ == "__main__":
    saved_records = load_records()
    add_record(saved_records)
