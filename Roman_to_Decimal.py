# Create a function which converts Roman numerals into decimal numbers

def roman_to_decimal():

    # Define each Roman numeral into its corresponding decimal number
    my_dictionary = {
        'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1
        }

    # Type your Roman numerals
    roman_numerals = input("Enter your Roman numerals here: ").strip().upper()

    result = 0
    previous_number = 0

    for numeral in roman_numerals:

        # Retrieve corresponding decimal value from given letter in Roman numeral
        current_number = my_dictionary[numeral]

        if current_number > previous_number:

            result = result + current_number - (2 * previous_number)

        else:

            result = result + current_number

        previous_number = current_number

    print(f"Your Roman numerals {roman_numerals} are equivalent to {result}")
    
    return result

# Execute function
roman_to_decimal()

        
            