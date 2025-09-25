def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Remove Task")
    print("5. Exit")

def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks in the list!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✔ Done" if task['done'] else "✗ Not Done"
            print(f"{i}. {task['title']} - {status}")

def add_task(tasks):
    title = input("\nEnter the task: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!")

def mark_done(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            choice = int(input("\nEnter task number to mark as done: "))
            if 1 <= choice <= len(tasks):
                tasks[choice-1]['done'] = True
                print("Task marked as done!")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

def remove_task(tasks):
    view_tasks(tasks)
    if tasks:
        try:
            choice = int(input("\nEnter task number to remove: "))
            if 1 <= choice <= len(tasks):
                removed = tasks.pop(choice-1)
                print(f"Removed task: {removed['title']}")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

def main():
    tasks = []
    while True:
        show_menu()
        choice = input("\nEnter your choice: ")
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            remove_task(tasks)
        elif choice == "5":
            print("\nExiting... Goodbye!")
            break
        else:
            print("Invalid choice, please try again!")

if __name__ == "__main__":
    main()
