

def write_file():
    task = input("Add Task: ")

    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    
def read_file():
    with open("tasks.txt","r") as file:
        for line in file:
            print(line)
    
def main():
    while True:
        check = input("add task to list? Y/N")
        if check == "Y":
            write_file()
        elif check == "N":
            read_list = input("read list? Y/N")
            if read_list == "Y":
                read_file()
            elif read_list == "N":
                break
            else:
                print("Invalid Input. Try Again")
        else:
            print("Invalid Input. Try Again")

main()
        
