import sys

FILE_PATH = 'todo_list.txt'

def main():
    display_options()



def display_todo_list():
    with open(FILE_PATH) as file:
        lines = file.readlines()
    if not lines:
        print("To-Do List is empty")
    else:
        print("\n📝 To-Do List:")
        for index, line in enumerate(lines, 1):
            print(f"{index}.{line.strip()}")

    display_options()



def add_task():
    with open(FILE_PATH, 'a') as file:
        file.write(f"{input('Enter the Task: ')}\n")

    display_options()



def mark_finished():
    line_to_delete = int(input("Number of the Task that's Finished: "))
    with open(FILE_PATH) as file:
        lines = file.readlines()
    with open(FILE_PATH, "w") as file:
        lines[line_to_delete-1] = f"{lines[line_to_delete-1].strip()} [F]\n"
        for line in lines:
            file.write(line)
    display_options()



def del_task():
    line_to_delete = int(input("Number of the Task to delete: "))
    with open(FILE_PATH) as file:
        lines = file.readlines()
        del lines[line_to_delete-1]
    with open(FILE_PATH, 'w') as file:
        for line in lines:
            file.write(f"{line}")
    display_options()



def display_options():
    print("\n------------**MENU**--------------\nEnter 1 to see your To-Do List\nEnter 2 to Create a New Task\nEnter 3 Mark Task as Finished\nEnter 4 to Delete a Task\nEnter 5 to Exit\n--------------------------------")
    try:
        user_input = int(input("Your Choice: "))
    except ValueError:
        print("Invalid Choice. Please Enter a Number from among the Options")
        display_options()
    else:
        match user_input:
            case 1:
                display_todo_list()
            case 2:
                add_task()
            case 3:
                mark_finished()
            case 4:
                del_task()
            case 5:
                sys.exit()
            case _ :
                print("Invalid Choice. Please Enter a Number from among the Options")
                display_options()



if __name__=="__main__":
    main()