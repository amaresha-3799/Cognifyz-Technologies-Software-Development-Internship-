tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added successfully!")

def update_task():
    show_tasks()
    num = int(input("Enter task number to update: "))
    new_task = input("Enter new task description: ")
    tasks[num - 1] = new_task
    print("Task updated!")

def delete_task():
    show_tasks()
    num = int(input("Enter task number to delete: "))
    tasks.pop(num - 1)
    print("Task deleted!")

while True:
    print("\n--- Task Manager ---")
    print("1. View Tasks\n2. Add Task\n3. Update Task\n4. Delete Task\n5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
