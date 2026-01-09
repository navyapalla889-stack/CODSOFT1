print("TO-DO LIST APPLICATION")
tasks = []
while True:
    print("\nChoose an option:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == '1':
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully")
    elif choice == '2':
        if not tasks:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)
    elif choice == '3':
        if not tasks:
            print("No tasks to update.")
        else:
            task_no = int(input("Enter task number to update: "))
            if 1 <= task_no <= len(tasks):
                new_task = input("Enter updated task:")
                tasks[task_no - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number.")
    elif choice == '4':
        if not tasks:
            print("No tasks to delete.")
        else:
            task_no = int(input("Enter task number to delete:"))
            if 1 <= task_no <= len(tasks):
                tasks.pop(task_no - 1)
                print("Task deleted successfully")
            else:
                print("Invalid task number.")
    elif choice == '5':
        print("Exiting To-Do List. Goodbye 5")
        break
    else:
        print("Invalid choice! Please select between 1 and 5.")