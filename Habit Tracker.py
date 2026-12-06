def habit_tracker():
    print("--Welcome to Habit Tracker--")
    habits = {"Gym": 0, "Coding": 0, "Studying": 0}

    while True:
        operation = input(
            "Enter a habit (Gym, Coding, Studying) or 'exit': "
        ).strip()

        if operation.lower() == "exit":
            print("\n--- Final Summary ---")
            print("Yeh raha tera total score:")
            print(habits)
            print("You have exited the Habit tracker. Keep crushing it! 🚀")
            break

        elif operation.lower() == "gym":
            habits["Gym"] += 1
            print(f"You have performed your workout {habits['Gym']} time(s).")
        elif operation.lower() == "studying":
            habits["Studying"] += 1
            print(f"You have studied {habits['Studying']} time(s).")
        elif operation.lower() == "coding":
            habits["Coding"] += 1
            print(f"You have written code {habits['Coding']} time(s).")
        else:
            print("No habit like this exists except for 'Gym', 'Coding', 'Studying'")


habit_tracker()
