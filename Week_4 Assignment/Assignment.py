def read_and_modify_file():
    filename = input("Enter the filename to read from: ")

    try:
        # Attempt to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
        
        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()

        # Define new file name
        new_filename = "modified_" + filename

        # Write modified content to new file
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"File processed successfully. Modified content saved to '{new_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: You do not have permission to read/write this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
read_and_modify_file()
