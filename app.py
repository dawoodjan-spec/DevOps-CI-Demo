
tasks = []

def show_menu():
    print("Hello CI from feature-update branch!")
    print("\n----Added new feature------")
    print("\n--- Simple To-Do App ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == '1':
        task = input("Enter a new task: ")
        tasks.append(task)
        print(f"✅ Task added: {task}")

    elif choice == '2':
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '3':
        if not tasks:
            print("No tasks to remove.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                num = int(input("Enter task number to remove: "))
                removed = tasks.pop(num - 1)
                print(f"🗑️ Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid number. Try again.")

    elif choice == '4':
        print("Goodbye! 👋")
        break

    else:
        print("Invalid choice. Try again.")
