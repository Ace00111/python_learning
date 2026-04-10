#A Command Line Interface (CLI) where a user can add tasks, view them, and delete them once finished.
tasks = []
def add_task(task):
    tasks.append(task)
    print(f"Task '{task}' added.") 
def view_tasks():
    if not tasks:
        print("No tasks in the list.")
    else:
        print("Tasks:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")
def delete_task(task_number):
    if 0 < task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)
        print(f"Task '{removed_task}' deleted.")
    else:
        print("Invalid task number.")
while True:
    print("\nTo-Do List CLI")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    choice = input("Choose an option: ")
    if choice == '1':
        task = input("Enter a task: ")
        add_task(task)
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        view_tasks()
        task_number = int(input("Enter the task number to delete: "))
        delete_task(task_number)
    elif choice == '4':
        print("Exiting the To-Do List CLI. Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")