# Create a function capable of yielding any three numbers which upon addition result in a given target

def three_number_sum(number_list, target):

    numbers_with_indices_list = []

    for i in range(len(number_list)):

        # Loop starts at index 2

        if i >= 2:

            complement = target - number_list[i]

            # Secondary loop for second number ends just prior first number index i (we need a combination of three numbers)

            for j in range(i):

                second_number = number_list[j]
                third_number = complement - second_number
                number_list_prior_index_j = number_list[:j]

                # List of all third number indices (as a number of same value can repeat couple times in the list)
                
                third_number_indices = [index for index, number in enumerate(number_list_prior_index_j) if number == third_number]

                # Tertiary loop taking into account third number even when repeating itself (hence, we opt for the index)

                for third_number_index in third_number_indices:

                    numbers_with_indices_dictionary = {
                        i: number_list[i], j: second_number, third_number_index: third_number
                    }

                    numbers_with_indices_list.append(numbers_with_indices_dictionary)

    return numbers_with_indices_list


number_list = [1, 3, 3, 2, 4, 0, 1]
target = 5

print(f"Three number combination with sum equaling {target} is:")
message_about_result = """
      A list of dictionaries. 
      Each dictionary has a first number followed by another one after the colon.
      First number represents index from input list while second one is the number used in sum calculation.
      """
print(message_about_result)
result = three_number_sum(number_list, target)
print(result)

        


