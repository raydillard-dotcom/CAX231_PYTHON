
from mypackage import utilities


def main() -> None:
    greeting = utilities.greet("Raymond")
    fact_value = utilities.factorial(5)

    print(greeting)
    print(f"Factorial of 5: {fact_value}")


if __name__ == "__main__":
    main()