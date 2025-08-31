
def get_todos(filepath= "todos.txt"):
    """ Read a text file and returns the todos list"""
    with  open(filepath , 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_arg, filepath= "todos.txt"):
    """ write the list of todos in file"""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

