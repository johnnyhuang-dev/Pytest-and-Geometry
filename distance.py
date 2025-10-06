import math

def euclidean_distance(x1, y1, x2, y2):
    """This function returns the Euclidean distance between the points
    (x1, y1) and (x2, y2)."""
    solution = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return solution
    # Replace this comment with your solution.


def main():
    """In this program, we prompt the user for two (x,y) points
    and compute the Euclidean distance between them."""
    x1 = float(input("Please enter the x component of your first point: "))
    y1 = float(input("Please enter the y component of your first point: "))
    x2 = float(input("Please enter the x component of your second point: "))
    y2 = float(input("Please enter the y component of your second point: "))
    distance = euclidean_distance(x1, y1, x2, y2)           
    print(f"The distance between your two points is {distance}.")


if __name__ == "__main__":
    main()
    