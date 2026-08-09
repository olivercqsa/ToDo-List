tasks = ["one","two","three"]

def show_tasks():
    with open("tasks.txt","r") as file:
        for line in file:
            print(line)
    pause = input("Press Enter to Continue")

def add_task():
    task = input("Add Task: ")
    with open("tasks.txt","a") as file:
        file.write(task + "\n")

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
