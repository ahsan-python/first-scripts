def reset_habits(habit_dict: dict[str, int]) -> dict[str, int]:
    """Reset all habits back to zero and return the updated mapping."""
    if not habit_dict:
        print("[-] No habits to reset.")
        return habit_dict

    for habit in habit_dict:
        habit_dict[habit] = 0
    print("[+] All habits have been reset back to zero. Fresh start!")
    return habit_dict


def show_progress(habit_dict: dict[str, int]) -> None:
    """Display current progress for all habits."""
    print("--Current Habit Progress--")
    for habit, count in habit_dict.items():
        print(f"{habit}: {count} time(s)")
    print("---------------------------------\n")


def habit_tracker() -> None:
    print("--Welcome to Habit Tracker--")
    habits: dict[str, int] = {"Gym": 0, "Coding": 0, "Studying": 0}
    lookup = {name.lower(): name for name in habits}

    while True:
        try:
            raw = input(
                "Enter a Habit ('Gym', 'Coding', 'Studying'), type 'reset' "
                "to clear all, or 'exit' to quit: "
            ).strip()
        except KeyboardInterrupt:
            print("\nPlease type 'exit' to quit.")
            continue
        except EOFError:
            print("\nExiting Habit tracker.")
            break

        command = raw.lower()

        if command == "exit":
            print("You have exited the Habit tracker!")
            break

        if command == "reset":
            habits = reset_habits(habits)
            show_progress(habits)
        elif command in lookup:
            canonical_name = lookup[command]
            habits[canonical_name] += 1
            show_progress(habits)
        else:
            print("Invalid input or no related habit performed.")


if __name__ == "__main__":
    habit_tracker()
