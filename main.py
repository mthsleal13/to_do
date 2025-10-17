import os

def menu ():
    print("\n" + "="*20)
    print("To-do List\n")
    print("1. Add Task")
    print("2. View Tasks")
    print("="*20)

def add_task (tasks):
    task = input("\nEnter a new task: ")
    tasks.append(task)
    os.system('clear')
    print(f'Task "{task}" added.')
    print("press Enter to continue...")
    input()
    return tasks

def view_tasks (tasks):
    if not tasks:
        print("\nNo tasks available.")
        print("press Enter to continue...")
        input()
    else:
        print("\nYour Tasks: ")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
            print("press Enter to continue...")
            input()
    return tasks

def main ():
    tasks = []
    while True:
        os.system('clear')
        menu()
        choice = input("\nChoose an option (1 - 2) or 'q' to quit: ")
        if choice == '1':
            tasks = add_task(tasks)
        elif choice == '2':
            os.system('clear')
            tasks = view_tasks(tasks)
        elif choice.lower() == 'q':
            print("Exiting the to-do list application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
