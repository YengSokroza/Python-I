from pathlib import Path

current_dir = Path(__file__).parent

file_path = current_dir / "tasks.txt"

def add_task():
    with open(file_path, "a") as task_file:
        new_task = input("Enter new task: ")
        task_file.write(new_task + "\n")


def view_tasks():
    with open(file_path, "r") as task_file:
        tasks = task_file.readlines()
        if tasks:
            for task in tasks:
                print(task, end='')
        else:
            print("No tasks found!")


while True:
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        break
    else:
        print("Invalid option")