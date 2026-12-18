def collatz_sequence() -> None:
    try:
        n = int(input("Enter a positive number: "))
        if n <= 0:
            print("Please enter a positive integer greater than 0.")
            return

        steps = 0

        # Jab tak n 1 nahi ho jata, loop chalega
        while n > 1:
            if n % 2 == 0:
                n = n // 2  # integer division
            else:
                n = (n * 3) + 1

            steps += 1
            print(f"Step {steps}: {n}")

        print(f"\nFinished! Total steps to reach 1: {steps}")

    except ValueError:
        print("Please enter a valid integer!")


def two_sum_numbers(numbers: list[int], targets: int) -> tuple[int, int] | str:
    left = 0
    right = len(numbers) - 1
    while left < right:
        current_sum = numbers[left] + numbers[right]

        if current_sum == targets:
            return numbers[left], numbers[right]

        elif current_sum < targets:
            left += 1
        else:
            right -= 1

    return "couldn't find the pair"


my_list = [2, 7, 11, 15, 18, 21]
target_number = 26
result = two_sum_numbers(my_list, target_number)

print("Target Number:", target_number)
print("Milne wale Numbers:", result)
collatz_sequence()
