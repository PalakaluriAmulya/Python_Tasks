Tasks=[]
print("Welcome to the To-Do List App!")
print("1) Add a tasks")
print("2) Delete tasks")
print("3) View tasks")
print("4) Exit")
while True:
    choice = input("Enter your choice: ")
    if choice == '1':
        task=input("Enter the Task:")
        Tasks.append(task)
        print(f"Task {task} added to the list successfully.")
    elif choice == '2':
        task=input("Enter the Task to delete:")
        if task in Tasks:
            Tasks.remove(task)
            print(f"Task {task} deleted from the list successfully.")
        else:
            print("Task not found.")
    elif choice == '3':
        print("To-Do-List:")
        for i, task in enumerate(Tasks):
            print(f"{i}. {task}")
    elif choice == '4':
        print("Exiting the To-Do List App. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")