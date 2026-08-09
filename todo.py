tasks = ["one","two","three"]

def show_tasks():
    print("my tasks: ")
    for task in tasks:
        print(task)

def add_task():
    task = input("Add a Task: ")
    tasks.append(task)
    print("Task Added.")

def menu():
    print("==================")
    print("  COOPERQSA TODO  ")
    print("==================")
    print("")
    print("1. Add a Task")
    print("2. View Tasks")
    print("3. Exit      ")
    print("")

def main():
    while True:
        menu()
        try:
            choice = int(input("Choose an Option: "))
            if choice == 1:
                add_task()

            elif choice == 2:
                show_tasks()

            elif choice == 3:
                break
        except ValueError:
            print("Invalid Input. Try Again")

main()
