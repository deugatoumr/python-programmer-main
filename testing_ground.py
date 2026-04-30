# Task is a dictionary containing information
# Dictionary structure: {key: value}
# ============================

task1 = [
    {
        "i.d": 1,
        "Title": "Learn Python",
        "Description": "Back end Python Development",
        "Priority": "High",
        "Status": "In Progress"
    }
]

print("First Task:")
print(f"Task Title: {task1[0]["Title"]}, Task Status: {task1[0]["Status"]}")

print()

tasks = [
    {
        "i.d": 1,
        "Title": "Learn Python",
        "Description": "Back end Python Development",
        "Priority": "High",
        "Status": "In Progress"
    },
    {
        "i.d": 2,
        "Title": "Build a Task Tracker",
        "Descrition": "Create a CLI Task Manager",
        "Priority": "Medium",
        "Status": "Not Started"
    }
]

print("All Tasks")

for task in tasks:
    print(f"[{task["i.d"]}] Task Title: {task["Title"]}, Task Prioity: {task["Priority"]}")


print(tasks)

def add_task(Title, Description = "Document the Task Tracker project", Priority = "Low", Status = "Not Started"):
    new_id = 1
    if tasks:
        new_id = max(tasks["i.d"] for task in tasks) + 1

    new_task = {
        "i.d": new_id,
        "Title": Title,
        "Description": Description,
        "Priority": Priority,
        "Status": Status
    }

    tasks.append(new_task)
    print(f"Title {Title} created successfully with i.d {new_id}")


def update_tasks(task_id, title = None, description = None, priority = None, status = None):

    if not tasks:
        print("There are no tasks to update.")
        return
    
    for task in tasks:

        if task["i.d"] == task_id:

            if title:
                task["Title"] = title
            if description:
                task["Description"] = description
            if priority:
                task["Priority"] = priority
            if status:
                task["Status"] = status

            print(f"Task {task_id} updated successfully.")
            return
        
        print(f"No task with i.d {task_id} was found.")


def delete_task(task_id):

    if not tasks:
        print("There are no tasks to delete")

    for i, task in enumerate(tasks):
        
        if task["i.d"] == task_id:
            removed = tasks.pop(i)
            print(f"Task [{task_id}] with title'{task["Title"]}' deleted successfully.")
            return
        
        print(f"Task with ID {task_id} not found.")


def palindrome_checker(number):

    number = input("Enter number here: ")

    try:

        integer = int(number)

    except ValueError:

        print("Invalid input. Please enter a valid integer.")
        return
    
    digit_list = str(integer)
    
    for digit in digit_list:

        i = (len(digit_list) // 2) - 1
        k = len(digit_list) - 1 - i

        if digit_list[i] != digit_list[k]:
            print("Number enterted is not a palindrome.")
            return
        
    print(f"{number} is a palindrome")


    import os
    import json

    FILENAME = "tasks.json"

    def load_tasks():

        if os.path.exists(FILENAME):
            
            try:
                with open(FILENAME, "r") as file:
                    return json.load(file)
            except json.JSONDecodeError:
                print("tasks.json is corrupted. Starting from an empty list.")
                return []
            
        else:
            return []



task1 = {
    "i.d": 1,
    "title": "learn python",
    "description": "backend development basics",
    "status": "in_progress",
    "priority": "high"
}

print("task 1")

print("")

print(task1)

print("")

print(f"task title: {task1['title']}, task status: {task1['status']}")

tasks = [
    {
        "i.d": 1,
        "title": "learn python",
        "description": "back end development basics",
        "status": "in_progress",
        "priority": "high"
    },
    {
        "i.d": 2,
        "title": "build task tracker",
        "description": "Create CLI task manager",
        "status": "standby",
        "priority": "medium"
    }
]

print("All tasks")

print("")

print(f"titles: {tasks[0]['title']}, {tasks[1]['title']}")
print(f"priorities: {tasks[0]['priority']}, {tasks[1]['priority']}")

for task in tasks:
    print(f"title: {task['title']}, priority: {task['priority']}")

task3 = {
    "i.d": 3,
    "title": "learn CRUD",
    "description": "learn how to create, read, update, & delete tasks",
    "status": "standby",
    "priority": "high"
}

tasks.append(task3)

print(tasks)



task1 = {
        "i.d": 1,
        "title": "learn python",
        "description": "back end python development",
        "status": "completed",
        "priority": "high"
    }

print("")

print("First Task:")

print("")

print(f"Task Title: {task1['title']}, Task Status: {task1['status']}")

tasks = [
    {
        "i.d": 1,
        "title": "learn python",
        "description": "back end python development",
        "status": "completed",
        "priority": "high"
    },
    {
        "i.d": 2,
        "title": "build task tracker",
        "description": "create CLI task manager",
        "status": "standby",
        "priority": "medium",
    }
]

task3 = {
    "i.d": 3,
    "title": "learn CRUD",
    "description": "Create, Read, Update and Delete data",
    "status": "standby",
    "priority": "low"
}

print("Third task:")

print("")

print(f"Task Title: {task3['title']}, Task Status: {task3['status']}")

tasks.append(task3)

print("")

print("All Tasks:")

print("")

for task in tasks:
    print(f"Task Title: {task['title']}, Task Status: {task['status']}.")

task1['title'] = "python web develpment"


task1 = {
    "i.d": 1,
    "title": "learn python",
    "description": "back end python development basics",
    "status": "completed",
    "priority": "high"
}

print("First Task")

print("")

print(f"Task Title: {task1['title']}, Task Status: {task1['status']}")

tasks = [
    {
        "i.d": 1,
        "title": "learn python",
        "description": "back end python development basics",
        "status": "completed",
        "priority": "high"
    },
    {
        "i.d": 2,
        "title": "build task tracker",
        "description": "create CLI task manager",
        "status": "standby",
        "priority": "medium",
    }
]

task3 = {
    "i.d": 3,
    "title": "learn CRUD",
    "description": "Create, Read, Update and Delete data fundamentals",
    "status": "standby",
    "priority": "low"
}

print("Third Task:")

print("")

print(f"Task Title: {task3['title']}, Task Status: {task3['status']}")

tasks.append(task3)

print("")

print("All Tasks:")

print("")

for task in tasks:
    print(f"Task Title: {task['title']}, Task Status: {task['status']}.")

task1['title'] = "python web development basics"


def create_task(title, description = "", status = "standby", priority = "low"):

    new_id = 1

    if tasks:
        new_id = max(task['i.d'] for task in tasks) + 1

    new_task = {
        "i.d"
    }




task1 = {
    "i.d": 1,
    "title": "Learn Python",
    "description": "Back End Python Web Development",
    "status": "In Progress",
    "priority": "High"
}

print("First Task:")

print("")

print(task1)

print("")

print(f"Task Title: {task1['title']}")
print(f"Task Status: {task1['status']}")

tasks = [
    {
        "i.d": 1,
        "title": "Learn Python",
        "description": "Back End Python Web Development",
        "status": "In Progress",
        "priority": "High"
    },
    {
        "i.d": 2,
        "title": "Build Task Manager",
        "description": "Create a New CLI Task Manager",
        "status": "Not Yet Started",
        "priority": "Medium"
    }
]

print("All Tasks:")

print("")

for task in tasks:

    print(f"Task I.D: {task['i.d']}, Task Title: {task['title']}, Task Status: {task['status']}")

