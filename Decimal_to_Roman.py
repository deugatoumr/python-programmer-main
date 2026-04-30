# Design a function capable of turning Decimal numbers into Roman numerals

def decimal_to_roman():

    roman_dictionary = {
        1: 'I', 5: 'V', 10: 'X', 50: 'L', 100: 'C', 500: 'D', 1000: 'M'
    }

    decimal_number = input("Enter your decimal number here: ").strip()

    roman_numerals = ''

    for i in range(0, len(decimal_number)):

        # Breakdown number into its constituents e.g 1994 = 1000 + 900 + 90 + 4
        number_constituent = int(decimal_number[i] + (len(decimal_number) - 1 - i) * '0')

        # Special cases like 1 & 5 or 10 & 50 or...
        unit_5 = int('5' + (len(decimal_number) - 1 - i) * '0')
        unit_1 = int('1' + (len(decimal_number) - 1 - i) * '0')

        m = number_constituent // unit_1
        r = number_constituent % unit_5

        if number_constituent <= int('3' + (len(decimal_number) - 1 - i) * '0'):

            roman_numerals += m * roman_dictionary[unit_1]

        elif number_constituent == int('4' + (len(decimal_number) - 1 - i) * '0'):

            roman_numerals += roman_dictionary[unit_1] + roman_dictionary[unit_5]

        elif number_constituent <= int('8' + (len(decimal_number) - 1 - i) * '0'):

            roman_numerals += roman_dictionary[unit_5] + r * roman_dictionary[unit_1]
        
        # For 9, 90 or 900
        else:

            roman_numerals += roman_dictionary[unit_1] + roman_dictionary[10 * unit_1]

    print(f"Number {decimal_number} in Roman numerals is equivalent to {roman_numerals}.")
    return roman_numerals


decimal_to_roman()


        








        



