# Two sum function

def indices_for_two_added_numbers(numbers, target):


    indices_list = []
    indices_dictionary = {}


    for i, number in enumerate(numbers):


        complement = target - number

        if complement in indices_dictionary:

            for index in indices_dictionary[complement]:

                indices_list.append([i, index])

        if number in indices_dictionary:

            indices_dictionary[number].append(i)

        else:

            indices_dictionary[number] = [i]
     

    print(f"Considering number: index format, numbers with respective indices are {indices_dictionary}")

    if len(indices_list) == 0:

        print(f"No numbers were found upon when added result in {target}")

        return []
    
    return indices_list



def target():

    while True:

    # Assign values to target

        target = int(input("Enter your number here: "))

        if type(target) != int:

            print("You didn't type a number. Please retry!")
            continue
        


def main():


    while True:

        # Set up list by manually entering elements in the iterable
    
        try:

            numbers = list(map(int, input("Enter number followed by a space: ").split()))

        except ValueError:

            print("You did not properly enter a number followed by a space.")
            continue

        target = target()

        result = indices_for_two_added_numbers(numbers, target)

        print(f"List {result} corresponds to indices for pair of numbers upon when added result in {target}")


if __name__ == '__main__':
    main()









import ast

def indices_for_two_added_numbers():

    while True:

        numbers = input("Enter number list in a format such as [0, 1, 2, 3, 4] here: ").strip()

        try:

            number_list = ast.literal_eval(numbers)


        except Exception:

            print("You did not properly enter a number list in the format such as [0, 1, 2, 3, 4]. Please retry!")
            continue

        if not isinstance(number_list, list):

            print("You did not properly enter a number list in the format such as [0, 1, 2, 3, 4]. Please retry!")
            continue

        print(f"We got your number list as {numbers}. We can now proceed to the next step.")
        break


    while True:

        type_number = input("Enter your target number here: ").strip()

        try:

            target = int(type_number)

        except ValueError:

            print("You did not properly enter a number. Please retry!")
            continue

        print(f"Each pair of numbers in the list that add up to {target} will be returned as a list of their respective indices.")
        break

    
    indices_list = []
    indices_dictionary = {}    

    for i, number in enumerate(number_list):

        complement = target - number

        if complement in indices_dictionary:

            for index in indices_dictionary[complement]:

                indices_list.append([i, index])

        if number in indices_dictionary:

            indices_dictionary[number].append(i)

        else:

            indices_dictionary[number] = [i]

    if len(indices_list) == 0:

        return []
    
    return indices_list




