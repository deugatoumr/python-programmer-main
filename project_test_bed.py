def process_pairs(integer_list):

    my_dictionary = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}

    roman_numerals = input("Type your roman numerals here: ").strip().upper()

    integer_list = []

    for letter in roman_numerals:

        integer_list.append(my_dictionary[letter])

    result = 0

    for i in range(0, len(integer_list), 2):

        k = i + 1

        first_number = integer_list[i]
        second_number = integer_list[k]

        f = integer_list[0]

        if integer_list[0] <= integer_list[1]:

            if first_number <= second_number:

                pair_result = first_number + second_number

            else:

                pair_result = abs(first_number - second_number)
        
        else:

            if integer_list[1] >= integer_list[2]:

                if first_number <= second_number:

                    pair_result = first_number + second_number

                else:

                    pair_result = abs(first_number - second_number)

            else:

                integer_list = integer_list[1:]

                first_number = integer_list[i]
                second_number = integer_list[k]

                if first_number <= second_number:

                    pair_result = f + first_number + second_number

                else:

                    pair_result = f + abs(first_number - second_number)

        result += pair_result

    







                


    

        



