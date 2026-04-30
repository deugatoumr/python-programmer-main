# Two sum function

def indices_for_two_numbers(numbers, target):


    indices_list = []
    indices_dictionary = {}


    for i, number in enumerate(numbers):


        complement_1 = target - number

    
        if number in indices_dictionary and i not in indices_dictionary[number]:

            indices_dictionary[number].append(i)

        if number not in indices_dictionary:

            indices_dictionary[number] = [i]


        if numbers[i + 1] not in indices_dictionary:

        
            for k in range(i + 1, len(indices_list)):

                complement_2 = complement_1 - numbers[k]

                if numbers[k] in indices_dictionary:

                    indices_dictionary[numbers[k]].append(i)

                else:

                    indices_dictionary[numbers[k]] = [k]

            

                if complement_2 in indices_dictionary:

                    for index in indices_dictionary[complement_2]:

                        indices_list.append([i, k, index])

        else:

            print(f"Considering number: index format, numbers with respective indices are {indices_dictionary}")

    if len(indices_list) == 0:

        print(f"No numbers were found upon when added result in {target}")

        return []
    
    return indices_list


numbers = [3, 1, 0, 1, 3, 3]

target = 5

result = indices_for_two_numbers(numbers, target)

print(f"List {result} corresponds to indices for pair of numbers upon when added result in {target}")

        