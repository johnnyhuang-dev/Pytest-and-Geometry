import math

def sphere_volume( radius ):
    """
    Returns the volume of a sphere given its radius.
    """
    # You need to implement this function.  Delete this comment and replace with your code.


def cube_volume( side_length ):
    """
    Returns the volume of a sphere given the length of a side.
    """
    # You need to implement this function.  Delete this comment and replace with your code.


def cylinder_volume( height, radius ):
    """
    Returns the volume of a cylinder given its height and radius.
    """
    # You need to implement this function.  Delete this comment and replace with your code.


def do_sphere():
    radius = get_positive_nonzero_value_from_user("What is the radius of your sphere? ")
    volume = sphere_volume(radius)
    print(f"The volume of your sphere is {volume}.")

def do_cube():
    """
    Write this procedure. You must make use of the get_positive_nonzero_value_from_user function.
    """
    # You need to implement this function.  Model your code after the code used
    # for do_sphere().  Delete this comment and replace with your code.


def do_cylinder():
    """
    Write this procedure. You must make use of the get_positive_nonzero_value_from_user function.
    """
    # You need to implement this function.  Model your code after the code used
    # for do_sphere().  Delete this comment and replace with your code.


def get_positive_nonzero_value_from_user(question):
    """
    Prompts the user with a question and ensures the input is a positive, non-zero value.
    """
    while True:
            answer = float(input(question))
            if answer > 0:
                return answer
            else:
                print("I’m sorry, but you must input a number greater than zero.")


def get_shape_choice():
    """
    Prompts the user for a shape choice. When the user enters 1, 2, or 3,
    the function returns that choice number.  The function will repeatedly prompt
    until it gets an input of 1, 2, or 3.  This function returns an int of 1, 2, or 3.
    """
    # You need to implement this function.  Delete this comment and replace with your code.


def main():
    print("This program can compute the volume of 3 different shapes.")
    shape_choice = get_shape_choice()
    
    if shape_choice == 1:
        do_sphere()
    elif shape_choice == 2:
        do_cube()
    elif shape_choice == 3:
        do_cylinder()
    else:
        print("This program has a bug. Illegal shape choice returned by get_shape_choice.")


# Run the main program
if __name__ == "__main__":
    main()
    