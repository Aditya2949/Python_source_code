# GUSSING GAME

# import random

# target = random.randint(1,100) # raante 1 to 100

# while True:
    
#     userChioce = input("Guess the number or Quit : ")
#     if(userChioce == "Quit"):
#         break
#     try :           # Handels the code exicution crashing...
#         userChioce = int(userChioce)
#         if(userChioce == target):
#             print("Succss : Correct Guess!")
#             break
#         elif(userChioce < target):
#             print("Your number was too small. Take a bigger Guess...")
#         else:
#             print("Your number was too big. Take a smaller Guess...")

#     except Exception as e :
#         print(f"You have entered wronge value:{e}")

# print("--------GAME OVER----------")


tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    print("Task added successfully!")

def remove_task():
    if not tasks:
        print("No tasks to remove.")
        return
    list_tasks()
    try:
        index = int(input("Enter task number to remove: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def list_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        print("Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def main():
    while True:
        print("\nOptions: 1. Add task  2. Remove task  3. List tasks  4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_task()
        elif choice == '2':
            remove_task()
        elif choice == '3':
            list_tasks()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()
