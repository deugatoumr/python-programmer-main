# Function to remove duplicates

def remove_duplicates(numbers):

    if not numbers:
        return 0  # Handle empty input
    
    k = 1

    for i in range(1, len(numbers)):

        if numbers[i] != numbers[k - 1]:
            numbers[k] = numbers[i]
            k += 1

    return k



# Wrapper to handle user input
def main():

    # Get input from the user
    try:

        numbers = list(map(int, input("Enter a list of numbers separated by spaces: ").split()))
    
    except ValueError:

        print("Invalid input. Please enter integers separated by spaces.")
        return

    # Call the function and get the result
    k = remove_duplicates(numbers)
    # Establish new list as being made exclusively of unique elements
    numbers[:] = numbers[:k]

    print(f"New list length: {k}")
    print(f"Modified list with unique elements: {numbers}")


# Execute the program
if __name__ == "__main__":

    main()