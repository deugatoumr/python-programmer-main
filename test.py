# create a function which which takes a list and a target and gives a list of lists corresponding to indices of numbers which when added give the target

import ast

def two_sum():


    while True:

        number_list = input("Enter a list here; for example [1, 2, 8, 5]: ").strip()

        try:

            numbers = ast.literal_eval(number_list)

        except Exception:

            print("You didn't enter a valid list. Please retry!")
            continue

        if not isinstance(numbers, list):
            print("Invalid list entered.")
            continue

        print("Valid list entered.")
        break

    
    while True:

        target_input = input("Enter your target number here: ").strip()

        try:

            target = int(target_input)

        except ValueError:

            print("You didn't type a number. Please retry!")
            continue

        print("Valid target number entered.")
        break
    
            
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


print(two_sum()) 




import os
import json

FILENAME = "tasks.json"

def load_tasks():

    if os.path.exists(FILENAME):

        try:

            with open(FILENAME, "r") as file:
                return json.load(file)
            
        except json.JSONDecodeError:

            print("Warning: json file is corrupted. Starting with an empty task list.")
            return []
        
    return []



def save_tasks():

    with open(FILENAME, "w") as file:

        json.dump(tasks, file, indent = 4)



tasks = load_tasks()



def create_tasks(title, description = "", status = "Not Started", priority = "Low"):

    if not title.strip():

        print("No output if title is empty")
        return
    
    new_id = 1

    if tasks:
        new_id = max(task["i.d"] for task in tasks) + 1

        task = {
            "i.d": new_id,
            "Title": title,
            "Description": description,
            "Status": status,
            "Priority": priority
        }

    tasks.append(task)

    save_tasks()

    print(f"Task [{new_id}] with Title {title} was created successfully.")
    return



def list_tasks(status_filter = None):

    if not tasks:

        print("There are no tasks to filter.")
        return
    
    for task in tasks:

        if status_filter and tasks["Status"] != status_filter:
            continue
            
        print(f"Task [{task["i.d"]}] with Status {status_filter} is considered")
        return
    

def update_tasks(new_id, title = None, description = None, status = None, priority = None):

    if not tasks:

        print("There are no tasks to update.")
        return
    
    for task in tasks:

        if task["i.d"] == new_id:

            if title:
                task["Title"] = title
            if description:
                task["Description"] = description
            if status:
                task["Status"] = status
            if priority:
                task["Priority"] = priority

            save_tasks()

            print(f"Task [{new_id}] was successfully updated.")
            return
        
        print(f"Task [{new_id}] could not be found.")
        return



def delete_task(new_id):

    if not tasks:

        print("There are no tasks to delete.")
        return
    
    for i, task in enumerate(tasks):

        if task["i.d"] == new_id:

            removed = tasks.pop(i)

            save_tasks()

            print(f"Task [{new_id}] with Title '{removed["Title"]}' was successfully deleted.")
            return
        
        print(f"Task with ID {new_id} was not found.")
        return
    

if __name__ == '__main__':

    create_tasks("Sample Task", "This is a sample task description.", "In Progress", "High")

    list_tasks()

    update_tasks(1, status = "Completed")

    list_tasks()

    delete_task(1)

    list_tasks()



def two_sum(number_list, target):


    indices_dictionary = {}
    indices_list = []

    for i, number in enumerate(number_list):
            
        complement = target - number

        if complement in indices_dictionary:

            for index in indices_dictionary[complement]:

                indices_list.append([index, i])

        if number in indices_dictionary:

            indices_dictionary[number].append(i)

        else:

            indices_dictionary[number] = [i]

    return indices_list        
    


import ast

def two_sum(number_list, target):

    while True:

        number_list = input("Enter list of number like [0, 2, 5, 7]: ").strip()

        try:

            numbers = ast.literal_eval(number_list)

        except Exception:

            print("Improper input, please retry.")
            continue

        if not isinstance(numbers, list):

            print("You didn't enter a valid list. Please retry!")
            continue

        target = input("Type any number heree: ").strip()

        try:

            result = int(target)

        except ValueError:

            print("You didn't type a number. Please retry!")
            continue

        print("Valid target number and number list entered.\n")
        break

    indices_list = []
    indices_dictionary = {}

    for i, number in enumerate(number_list):

        complementary = target - number

        if complementary in indices_dictionary:

            for index in indices_dictionary[complementary]:

                indices_list.append([index, i])

            if number not in indices_dictionary:

                indices_dictionary[number] = [i]

        else:
                
            indices_dictionary[number].append(i)

    if not indices_list:

        print(f"No two numbers add up to {target}. Please retry!")
        return []
        
    return indices_list


