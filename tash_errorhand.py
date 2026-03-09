# Error Handling in Python
# 1. Handling FileNotFoundError
try:
    with open("non_existent_file.txt", 'r') as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: The file was not found.")

print("-" * 20)

# 2. Handling ValueError
try:
    user_input = input("Enter a number: ")
    number = int(user_input)
    print(f"You entered the number: {number}")
except ValueError:
    print("Error: Invalid input. Please enter a valid number.")

print("-" * 20)

# 3. Using else and finally
def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    else:
        print(f"The result of {x} / {y} is: {result}")
    finally:
        print("Executing finally block. This always runs.")

divide(10, 2)
print("-" * 10)
divide(10, 0)

print("-" * 20)

# 4. Handling multiple exceptions
try:
    num = int(input("Enter another number: "))
    result = 100 / num
    print(f"100 / {num} = {result}")
except (ValueError, ZeroDivisionError) as e:
    print(f"An error occurred: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
