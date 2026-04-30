# Create a function which checks for a palindrome

# Define it first
def palindrome_checker(integers):

    for i in range(len(integers) // 2):

        k = len(integers) - 1 - i

        if integers[i] != integers[k]:

            print("This is not a palindrome")
            return False
        
    print("Number entered is definitely a palindrome.")
    return True


# This is the execution function
def main():

    while True:

        print("Only enter a number made up of at least two digits. Nothing else!")
      
        integers = input("Type in your number here: ").strip().lower()
            
        if not integers.isdigit() or len(integers) < 2:

            print("Your input does not match all requirements. Please try again!")
            continue

        print("You did provide a valid positive integer of at least 2 digits, we can now proceed.")
        print("Testing...")
        print("")

        # Call upon previously defined palindrome checker function
        print(f"Palindrome test result came as: {palindrome_checker(integers)}")
        print("")

        # Second try opportunity
        retry = input("Do you want to try another number? Type 'yes' or 'no' here: ").strip().lower()
        
        if retry != 'yes':
             
            print("Your answer isn't 'yes' which implies you no longer want another trial.")
            print("Goodbye then!")
            break

# Call upon execution function
if __name__ == '__main__':

    main()


        
# Version 2 of the palindrome checker with improved structure



def get_input():

    while True:

        numbers = input("Enter number here: ").strip()

        if numbers.isdigit() and len(numbers) >= 2:
            
            print("You did provide a valid positive integer of at least 2 digits, we can now proceed.")
            return numbers
    
        print("Number entered is either negative or has less than two digits long or input simply includes space, letters or special characters.")
        print("Please try again.")
        continue

def palindrome_checker(numbers):

    if numbers == numbers[::-1]:

        print(f"congratulations! {numbers} is a palindrome.")
        return True
    
    print(f"Unfortunately, {numbers} isn't a palindrome.")
    return False
    
def trials():

    retry = input("That said; if you want to try another number type letter 'y' for YES or 'n' for NO: ").strip().lower()
    return retry == 'y'

def main():

    while True:

        numbers = get_input()
        palindrome_checker(numbers)

        if not trials():

            print("Since your response isn't YES, we understand you have no desire to proceed.")
            print("Goodbye!")
            break
    
    
