
tasks = []

print("===== WELCOME TO TASK MANAGEMENT APP =====")

total_task = int(input("How many tasks do you want to add initially? = "))

for i in range(1, total_task + 1):
    task_name = input(f"Enter task {i} = ")
    tasks.append({"name": task_name, "status": "Pending"})


while True:

    print("\n===== TASK MANAGEMENT APP =====")
    print("1. Add Task")
    print("2. Update Task")
    print("3. Delete Task")
    print("4. View All Tasks")
    print("5. Mark Task as Completed")
    print("6. Search Task")
    print("7. Exit")

    operation = int(input("Enter your choice = "))

    if operation == 1:

        add = input("Enter new task = ")

        tasks.append({"name": add, "status": "Pending"})

        print("Task added successfully!")

    elif operation == 2:

        updated_val = input("Enter task name you want to update = ")

        for task in tasks:

            if task["name"].lower() == updated_val.lower():

                up = input("Enter new task name = ")

                task["name"] = up

                print("Task updated successfully!")
                break

        else:
            print("Task not found.")

    elif operation == 3:

        del_val = input("Enter task name you want to delete = ")

        for task in tasks:

            if task["name"].lower() == del_val.lower():

                tasks.remove(task)

                print("Task deleted successfully!")
                break

        else:
            print("Task not found.")

    elif operation == 4:

        print("\n===== YOUR TASKS =====")

        if len(tasks) == 0:
            print("No tasks available.")

        else:
            for i, task in enumerate(tasks, 1):

                print(f"{i}. {task['name']} [{task['status']}]")

    elif operation == 5:

        task_name = input("Enter task name to mark as completed = ")

        for task in tasks:

            if task["name"].lower() == task_name.lower():

                task["status"] = "Completed"

                print("Task marked as completed!")
                break

        else:
            print("Task not found.")

    elif operation == 6:

        search = input("Enter task name to search = ")

        found = False

        for i, task in enumerate(tasks, 1):

            if search.lower() in task["name"].lower():

                print(f"{i}. {task['name']} [{task['status']}]")

                found = True

        if found == False:
            print("Task not found.")
    
    elif operation == 7:

        print("Thank you for using Task Management App!")
        print("Closing the program...")
        break

    else:
        print("Invalid choice. Please try again.")
