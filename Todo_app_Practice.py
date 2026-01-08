todos = []
while True:
    user_action = input("Enter add, show, edit or exit: ")
    match user_action:
        case "add":
            todos.append(input("Enter a task: "))
        case "show":
            print(todos)
        case "exit":
            break
        case "edit":
            number = int(input("Enter a number: "))
            number = number - 1
            todos[number] = input("Enter a task: ")
        case _:
            print("Invalid input")

