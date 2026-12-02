
def validate_age(age: int) -> None:
    if age < 0 or age > 120:
        raise ValueError(f"Invalid age ({age}): must be between 0 and 120 inclusive.")


def main() -> None:
    try:
        raw_input = input("Enter your age: ").strip()
        age = int(raw_input)
        validate_age(age)
    except ValueError as exc:
        print(f"Error: {exc}")
    else:
        print(f"Age {age} is accepted.")


if __name__ == "__main__":
    main()