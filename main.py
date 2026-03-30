import todo_module

while True:
    print("\n--- TO DO LIST ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        todo_module.view_tasks()

    elif choice == '2':
        task = input("Enter task: ")
        todo_module.add_task(task)

    elif choice == '3':
        todo_module.view_tasks()
        try:
            num = int(input("Enter task number: "))
            todo_module.remove_task(num)
        except:
            print("Invalid input!")

    elif choice == '4':
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")