# Import math module to use mathematical functions and constants, such as pi for circle area calculation.

import math

# Define function to calculate each geometric shape's area, taking the necessary parameters for each shape.
# Instruct function to only accept input positive float values for the dimensions of the shapes, and output positive float values for the area calculations. 

def square_area(side: float) -> float:

    return side ** 2


def rectangle_area(length: float, width: float) -> float:

    return length * width


def circle_area(radius: float) -> float:

    return math.pi * (radius ** 2)



def triangle_area(base: float, height: float) -> float:

    return (base * height) / 2
    

# Define a function to get positive float input from the user, which will be used for the dimensions of the shapes. 
# The function will continuously prompt the user until a valid positive float is entered which will later be used for the area calculations.
# Remember that geometric shape area calculation function demands a positive float input.
# This is a classic function for generalising prompt input and validation, which can be reused for any positive float input requirement in the program.

def get_positive_float(prompt: str) -> float:

    # Create loop to force user to enter a valid positive float input.

    while True:

        try:

            value = float(input(prompt))
                              
            if value <= 0:
                raise ValueError("This isn't a positive number, please try again!")
                                
            return value

        except ValueError:
            
            print("You entered an invalid input. Please try again and enter a positive number.")



def main():

    # Call upon the generalised input function while specifying the adequate prompt (as the input in this case) for each variable. 
    # Ensuring that all inputs are positive floats as required by the area calculation functions.

    side = get_positive_float("Enter side value here: ")
    length = get_positive_float("Enter length value here: ")
    width = get_positive_float("Enter width value here: ")
    base = get_positive_float("Enter base value here: ")
    height = get_positive_float("Enter height value here: ")
    radius = get_positive_float("Enter radius value here: ")
                                                         
    print(f"Square area is equal to: {square_area(side):.2f} cm²")
    print(f"Rectangle_area is equal to: {rectangle_area(length, width):.2f} cm²")
    print(f"Triangle area is equal to: {triangle_area(base, height):.2f} cm²")
    print(f"Circle area is equal to: {circle_area(radius):.2f} cm²")


if __name__ == "__main__":

    main()
                                