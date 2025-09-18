import os  # Importing the os module for working with files and directories


# Main entry point of the program
def main():
    while True:
        program_menu()  # Show the main menu
        option = get_opinion()  # Get user's menu choice
        if option == 1:  # Option 1 → Rename files
            folder = get_folder()  # Get folder path from user
            if not folder:  # If "back" was chosen, return to menu
                continue
            else:
                file_type = get_file_type()  # Ask user which file type to rename
                file_format = (
                    get_file_formate()
                )  # Ask user which renaming format to use
                get_files(folder, file_type, file_format)  # Process the files
        elif option == 2:  # Option 2 → Exit program
            print("Exiting program\n Goodlook!")
            break


# Get user choice (1 or 2)
def get_opinion():
    while True:
        try:
            option = int(input("Enter your choice (1-2): "))
            if 0 < option <= 2:  # Ensure valid input
                return option
            else:
                print("Provide option between 1 and 2")
        except ValueError:  # Handle invalid (non-numeric) input
            print("Provide valid option")


# Display program menu
def program_menu():
    print(
        f"{('='*30)}"
        "\nBATCH FILES RENAMER"
        f"\n{('='*30)}"
        "\n1.Enter folder path that contain files to be renamed."
        "\n2.Exit Program"
    )


# Get files of a specific type and format them
def get_files(folder, file_type, file_formate):
    selected_files = selected_file_type(file_type, folder)  # Filter files by type
    selected_file_formate(file_formate, selected_files, file_type)  # Apply renaming


# Rename files according to the chosen format
def selected_file_formate(file_formate, selected_files, file_type):
    get_file_name = input("\nEnter you new name for file files like John.jpg: ").strip()

    # Ask confirmation before renaming
    if preview(file_formate, file_type):
        attempt = 1
        for file in selected_files:
            file_path, file_name = os.path.split(file)  # Split file path and name
            file_name_ext = file_name.split(".")[1]  # Extract file extension

            # Generate new file name based on format
            new_file_name = set_new_file_name(
                file_formate, get_file_name, file_name_ext, attempt
            )
            rename_file_path = os.path.join(file_path, new_file_name)

            # Rename only if new name does not already exist
            if not os.path.exists(rename_file_path):
                os.rename(file, rename_file_path)
            attempt += 1

        print(
            "\nFiles Renames Successfully\nIf you din't got file sequence\nthen try to change the format of file "
        )
    else:
        print("NO File Renames")


# Generate new file name according to the chosen renaming style
def set_new_file_name(file_formate, get_file_name, file_name_ext, attempt):
    getted_file_name = [get_file_name, attempt]
    if file_formate.lower() == "prefix":  # Add numbering as suffix
        return f"{getted_file_name[0]}-{getted_file_name[1]}.{file_name_ext}"
    elif file_formate.lower() == "suffix":  # Add numbering as prefix
        return f"{getted_file_name[1]}-{getted_file_name[0]}.{file_name_ext}"
    else:  # Default → Sequential numbering with "00"
        return f"{getted_file_name[1]}00-{getted_file_name[0]}.{file_name_ext}"


# Ask confirmation before renaming
def preview(file_formate, file_type):
    print(f"\nDO you want to convert you all {file_type} into {file_formate}")
    message = f"press any key for Yes or write No for not :"
    action = input(message)
    return False if action.lower() == "no" else True


# Select files of a specific type from the folder
def selected_file_type(file_type, folder):
    files_list = []
    for root, dirs, files in os.walk(folder):  # Traverse all directories & files
        for file in files:
            try:
                file_path = os.path.join(root, file)
                extension = (
                    os.path.splitext(file_path)[1].lower().strip(".")
                )  # Extract extension
                if extension == file_type.lower():  # Match with chosen file type
                    files_list.append(file_path)
            except (FileNotFoundError, PermissionError):  # Skip problematic files
                continue
    return files_list


# Ask user to select file renaming format
def get_file_formate():
    file_format_list = ["PREFIX", "SUFFIX", "SEQUENTIAL NUMBERING"]
    prefix = f"{file_format_list[0]}: Add text at the start → project_file1.txt"
    suffix = f"{file_format_list[1]}: Add text at the end → file1_final.txt"
    numeric_seq = f"{file_format_list[2]}: image_001.jpg, image_002.jpg"
    file_formates_option = [prefix, suffix, numeric_seq]

    print(f"\n Select the format you want to your file")
    for i, file_formate in enumerate(file_formates_option):
        print(f"• {file_formate}")
    return get_option(file_format_list)  # Get validated option


# Ask user which type of files they want to rename
def get_file_type():
    list_file_types = ["CSV", "JPG", "TXT"]
    file_types = [
        "CSV for CSV Files",
        "JPg for IMAGE Files",
        "TXT for TEXT Files",
    ]
    print(f"\nFILE TYPES MENU")
    for i, file_type in enumerate(file_types):
        print(f"• {file_type}")
    return get_option(list_file_types)  # Get validated option


# Helper function to validate user option input
def get_option(option_list):
    while True:
        option = input("\nEnter you choose: ").strip().upper()
        if not option:
            print("Plesse write a option")
        elif option in option_list:
            return option
        else:
            print("Invalid option")


# Get folder path from user
def get_folder():
    while True:
        print("\nTo go back to menu write back")
        print("To rename files provide folder path")
        folder = input("Write back or give you path here: ").strip()
        if not folder:  # Empty input
            print("Please give a folder path")
        elif not os.path.exists(folder):  # Invalid path
            if folder.lower() == "back":  # Return to menu
                return None
            else:
                print("Provide a valid folder path or write exit")
        else:  # Valid folder path
            return folder


# Run the program
if __name__ == "__main__":
    main()
