
# PERSONAL MINI-TOOLKIT
# A collection of three useful Python tools.

# Store tasks for the To-Do List
tasks = []


# TOOL 1: Simple Calculator
# Performs addition, subtraction, multiplication and division.
def simple_calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        operation = input("Enter your choice (1-4): ")

        if operation == "1":
            result = num1 + num2
        elif operation == "2":
            result = num1 - num2
        elif operation == "3":
            result = num1 * num2
        elif operation == "4":
            if num2 == 0:
                print("Sorry, you cannot divide by zero.")
                return
            result = num1 / num2
        else:
            print("Invalid operation. Please try again.")
            return

        print(f"The result is: {result}")

    except ValueError:
        print("Please enter valid numbers.")


# TOOL 2: To-Do List
# Allows users to add, view and remove tasks.
def todo_list():
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            task = input("Enter your task: ").strip()

            if task:
                tasks.append(task)
                print(f"Task '{task}' added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")

                try:
                    task_number = int(
                        input("Enter the task number to remove: ")
                    )

                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Task '{removed}' removed successfully!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


# TOOL 3: Even Number Checker
# Checks whether a number is even or odd.
def even_number_checker():
    print("\n--- EVEN NUMBER CHECKER ---")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")

    except ValueError:
        print("Please enter a valid whole number.")


# MAIN MENU
# Keeps displaying the menu until the user chooses to quit.
def main():
    print("================================")
    print("WELCOME TO MY PERSONAL TOOLKIT!")
    print("================================")

    while True:
        print("\nChoose a tool:")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Even Number Checker")
        print("4. Quit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            simple_calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            even_number_checker()

        elif choice == "4":
            print("\nThank you for using my toolkit!")
            print("Goodbye. Have a wonderful day!")
            break

        else:
            print(f"Sorry, '{choice}' is not a valid choice.")
            print("Please select an option between 1 and 4.")


# Start the program
if __name__ == "__main__":
    main()
