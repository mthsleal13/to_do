import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return [line.strip() for line in file]

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for t in tasks:
            file.write(t + "\n")

def add_task (tasks):
    task = input("\nEnter a new task: ")
    tasks.append(task)
    save_tasks(tasks)
    os.system("clear")
    print(f"Task {task} added.")
    return tasks

def view_tasks (tasks):
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks: ")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    return tasks

def delete_task (tasks):
    os.system("clear")
    view_tasks(tasks)
    choice = input("\nEnter the number of the task to delete: ")
    if choice.isdigit() and 1 <= int(choice) <= len(tasks):
        removed = tasks.pop(int(choice)-1)
        save_tasks(tasks)
        print(f"Task {removed} deleted.")
    else:
        print("\nInvalid number.")
    return tasks

def menu ():
    print("\n" + "="*20)
    print("To-do List\n")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("="*20)

def main ():
    tasks = load_tasks()
    while True:
        os.system("clear")
        menu()
        choice = input("\nChoose an option (1 - 2) or 'q' to quit: ")
        if choice == "1":
            tasks = add_task(tasks)
            input("\nPress enter to continue...")
        elif choice == "2":
            os.system("clear")
            tasks = view_tasks(tasks)
            input("\nPress enter to continue...")
        elif choice == "3":
            tasks = delete_task(tasks)
            input("\nPress enter to continue...")
        elif choice.lower() == "q":
            print("Exiting the to-do list application.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
