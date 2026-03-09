import os

# Define the file name
file_name = "tashtext.txt"

# 1. Create and write to a file
def create_and_write_file(file_name):
    with open(file_name, 'w') as file:
        file.write("Hello, world!\n")
        file.write("This is a sample file for file handling types in Python.\n")
        file.write("Goodbye!\n")
    print(f"File '{file_name}' created and written to.")

# 2. Read from a file
def read_file(file_name):
    if os.path.exists(file_name):
        with open(file_name, 'r') as file:
            content = file.read()
            print("File content:")
            print(content)
    else:
        print(f"File '{file_name}' does not exist.")

# 3. Save/overwrite the file (this is done in the writing part, but just for clarification)
def save_file(file_name, new_text):
    with open(file_name, 'w') as file:
        file.write(new_text)
    print(f"File '{file_name}' saved with new content.")

# 4. Open a file (this is the same as reading it)
def open_file(file_name):
    read_file(file_name)

# 5. Check if a file exists
def file_exists(file_name):
    return os.path.exists(file_name)

# Main function to execute the file handling operations
def main():
    # Checking if the file exists before creating it
    if not file_exists(file_name):
        create_and_write_file(file_name)
    
    # Read the file
    read_file(file_name)

    # Save (overwrite) the file with new content
    new_content = "This is new content for the file of Python file handling."
    save_file(file_name, new_content)

    # Open (read) the file again
    open_file(file_name)

# Run the main function
if __name__ == "__main__":
    main()
