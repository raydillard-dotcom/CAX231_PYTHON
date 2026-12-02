
def main() -> None:
    numbers: list[int] = []

    while True:
        print("\n*** Integer List Manager ***")
        print("(a) Add a number")
        print("(b) Remove a number")
        print("(c) Display the list")
        print("(d) Quit")

        choice = input("Select an option (a-d): ").strip().lower()

        if choice == "a":
            try:
                value = int(input("Enter an integer to add: "))
                numbers.append(value)
                print(f"Added {value} to the list.")
            except ValueError:
                print("Error: Please enter a valid integer.")

        elif choice == "b":
            if not numbers:
                print("Error: The list is empty. Nothing to remove.")
                continue

            try:
                index = int(input(f"Enter the index to remove (0 to {len(numbers) - 1}): "))
                removed = numbers.pop(index)
                print(f"Removed {removed} from index {index}.")
            except ValueError:
                print("Error: Index must be a valid integer.")
            except IndexError:
                print(f"Error: Index out of range. Valid indices are 0 to {len(numbers) - 1}.")

        elif choice == "c":
            print(f"Current list: {numbers}")

        elif choice == "d":
            print("Exiting program.")
            break

        else:
            print("Error: Invalid option. Please choose a, b, c, or d.")


if __name__ == "__main__":
    main()