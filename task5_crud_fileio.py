FILENAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. View Tasks\n2. Add Task\n3. Update Task\n4. Delete Task\n5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            tasks.append(input("Enter new task: "))
            save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            idx = int(input("Enter task number to update: ")) - 1
            tasks[idx] = input("Enter updated task: ")
            save_tasks(tasks)
        elif choice == "4":
            show_tasks(tasks)
            idx = int(input("Enter task number to delete: ")) - 1
            tasks.pop(idx)
            save_tasks(tasks)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

main()
