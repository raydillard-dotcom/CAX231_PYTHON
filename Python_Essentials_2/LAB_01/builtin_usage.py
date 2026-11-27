
import math
import platform
import random


def main() -> None:
    #Generate a random integer between 1 and 100
    random_number = random.randint(1, 100)

    #Compute the square root and round down with math.floor
    sqrt_value = math.sqrt(random_number)
    floored_sqrt = math.floor(sqrt_value)

    #Retrieve OS name and Python runtime version from platform
    os_name = platform.system()
    python_version = platform.python_version()

    #Print descriptive output messages
    print(f"Random Number: {random_number}")
    print(f"Square Root (floored): {floored_sqrt}")
    print(f"Operating System: {os_name}")
    print(f"Python Version: {python_version}")


if __name__ == "__main__":
    main()