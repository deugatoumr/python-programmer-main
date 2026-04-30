# Create a number guessing game

# We first need to import the random module 
# Randomization is a tricky function to design so we need to delegate it; hence:
import random

def random_positive_number_till(x):

    return random.randint(0, x) # Randomization from 1 to x-1



def main():

    # Set limit for number selection
    print("Enter range limit for random number")
    x = int(input("Random number should be between 1 and (type it here): "))
    random_number = random_positive_number_till(x)

    
    while True:

        # Enter number n such that 1 <= n <= x-1
        guessed_number = int(input(f"Enter any number from 1 to {x}: "))

        if not guessed_number.isdecimal() or guessed_number > x:
            
            print("Either your input wasn't a number or it is a number just out of range.")
            print("Please try again!")
            continue

        # If condition is met, now check if n matches random_number
        if guessed_number < random_number:

            print("Number you guessed is lower than selected random number.")
            print("Please choose a higher number and try again!")
            continue

        elif guessed_number > random_number:

            print("Number you guessed is higher than selected random number.")
            print("Please choose a lower number and try again!")
            continue

        else:
            
            print("Congratulations! You guessed the right number!")
            break
    
    return random_number
            

# Execute main function
if __name__ == '__main__':

    print(f"That number is: {main()}.")








import random

def random_positive_integer(x):

    return random.randint(0, x)
    

def main():

    while True:

        try:

            x = int(input("Enter any positive integer here: ").strip())

        except ValueError:

            print("You didn't enter a valid interger. Please try again!")
            continue

        if x < 0:

            print("Integer entered isn't of a positive value. Please try again!")
            continue

        print("Value entered is a valid positive integer. We can now proceed.")
        break

    random_number = random_positive_integer(x)

        
    while True:

        try:

            guessed_number = int(input(f"Enter any positive integer from 0 to {x}: ").strip())

        except ValueError:

            print("You didn't enter a valid interger. Please try again!")
            continue

        if guessed_number < 0 or guessed_number > x:

            print("Integer entered isn't of a positive value or is out of range. Please try again!")
            continue

        if guessed_number < random_number:

            print("Integer entered is numerically lower than the random number. Please try again with a higher number!")
            continue

        elif guessed_number > random_number:

            print("Integer entered is numerically higher than the random number. Please try again with a lower number!")
            continue

        else:

            print("Congratulations! You guessed the right number!")
            break

    return random_number


if __name__ == '__main__':

    print(f"That number is: {main()}.")

    


    




    
