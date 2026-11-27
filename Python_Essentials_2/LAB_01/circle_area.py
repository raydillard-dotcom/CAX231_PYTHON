
import math

def circle_area(radius: float) -> float:
    """Calculate and return the area of a circle given its radius."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * (radius**2)

def convert_distance(km):
    m = km * 1000
    return m

PI = 3.141592653589793

def circle_area(radius):
    """Calculate and return the area of a circle given its radius."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return PI * (radius**2)

if __name__ == "__main__":
    r = float(input("Enter the radius: "))
    print(f"Area: {circle_area(r)}")

#PI=3.141592653589793