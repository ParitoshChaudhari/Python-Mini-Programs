import json
import time


# Configurations
FILE_NAME = "todos.txt"
todo_status = ["todo","in_progress","completed"]
todo_priority = ["low","medium","high","very_high"]


# Helper Functions
def load_todos():
    '''load todos from its file'''
    try:
        with open(FILE_NAME,'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []



def save_todo(todos):
    '''Helper function to save todos in file'''
    with open(FILE_NAME,'w') as file:
        json.dump(todos,file)


def todo_priority_helper(todo_priority):
    '''List all Todo Priority , take input from user and send back priority'''
    
    # list all available priority
    print("All Available Priorites")
    for index,priority in enumerate(todo_priority,start=1):
        print(f"{index} - {priority}")
        
    print("Please Enter your Priority number")
    user_todo_priority = int(input("Enter Your Priority Number : "))

    if user_todo_priority > len(todo_priority):
        print("Invalid Priority Number")
    
    # take priority index from user
    user_selected_todo_priority = None
    for key,value in enumerate(todo_priority,start=1):
        if key == user_todo_priority:
            user_selected_todo_priority = value

    # send it back to use
    return user_selected_todo_priority


def todo_status_helper(todo_status):
    '''List All Status of todo and return user selected status'''
    
    # print all available status
    print("All Available Status")
    for index,status in enumerate(todo_status,start=1):
        print(f"{index} - {status}")


    # user will selecte status
    # print("Enter Your Status Number")
    todo_status_id = int(input("Enter your status number : "))

    if todo_status_id > len(todo_status):
        print("Invalid Status Id")

    todo_status_user_selected = None
    for index,status in enumerate(todo_status,start=1):
        if index == todo_status_id:
            todo_status_user_selected = status

    # return that status
    return todo_status_user_selected


def change_todo_status(todos):
    '''Take Todo ID and only update its status'''

    # take todo id from user
    todo_id = int(input("Enter Todo Id which status you want to update : "))

    # prompt for all availle status
    todo_status_user_selected = todo_status_helper(todo_status)
    
    # set value
    todos[todo_id-1]['status'] = todo_status_user_selected
    
    

# Main functions
def list_all_todos(todos):
    '''List All Todos from file'''
    for index,todo in enumerate(todos,start=1):
        print(f"Todo Id : {index} - Title : {todo['title']} \n Description : {todo.get('description')} \n Status : {todo.get('status')} \n Priority: {todo.get('priority')} \n creation_time : {todo.get('creation_time')} \n updation_time : {todo.get('updation_time')} ")


def add_new_todo(todos):
    '''Add New Todo in file'''
    title = input("Enter Todo titile : ")
    description = input("Enter Todo Description : ")
    status = todo_status[0] # default
    # priority = todo_priority[0] # default if not given
    # user_todo_priority = input()
    priority = todo_priority_helper(todo_priority)
    creation_time = time.strftime("%d-%m-%Y %I:%M:%S:%p")
    # updation_time = None
    todos.append({'title':title,"description":description , "status":status,"priority":priority,"creation_time":creation_time})
    # save_todo(todos) #not needed i think


def update_todo(todos):
    '''Take Todo Id and update entire information'''

    # Take todo id from user
    todo_id = int(input("Enter Todo Id which You want to Update : "))

    if todo_id > len(todos) and todo_id <= 0:
        print("Invalid Todo Id")

    # take all information again which were taken while creation 
    title = input("Enter Updated Todo titile : ")
    description = input("Enter Updated Todo Description : ")
    status = todo_status[0]
    priority = todo_priority_helper(todo_priority)
    creation_time = todos[todo_id-1].get('creation_time')
    updation_time = time.strftime("%d-%m-%Y %I:%M:%S:%p")

    # save it
    todos[todo_id-1] = {'title':title , 'description':description , "status":status,"priority":priority,"creation_time":creation_time,"updation_time":updation_time}
    save_todo(todos)
    
    
    
def delete_todo(todos):
    '''Delete Todo By Id'''

    # Get Todo id from user
    todo_id = int(input("Enter Todo Id Which you want to delete : "))


    # Check id range is valid or not
    if todo_id > len(todos) and todo_id <= 0:
        print("Invalid Todo Id")

    # delete it
    del todos[todo_id-1]
    save_todo(todos)




def main():
    todos = load_todos()
    while True:
        print("*" * 60)
        print("ToDo Manager")
        print("1. List all Todos")
        print("2. Add New Todo")
        print("3. update Todo")
        print("4. delete Todo")
        print("5. Update Todo Status")
        print("6. Exit")

        choice = int(input("Enter your choice : "))

        match choice:
            case 1:
                list_all_todos(todos)
    
            case 2:
                add_new_todo(todos)
    
            case 3:
                update_todo(todos)
    
            case 4:
                delete_todo(todos)

            case 5:
                change_todo_status(todos)
    
            case 6:
                break

            case _:
                print("Invalid Selection")


if __name__ == "__main__":
    main()