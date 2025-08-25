def modify_file_content(input_file, output_file):
    try:
        with open(input_file, 'r') as infile:
            print(f"Successfully opened '{input_file}'. Reading content...")
            content = infile.read()
            print("Content read successfully")

        modified_content = content.upper()
        print("Content converted to uppercase")

        with open(output_file, 'w') as outfile:
            print(f"Writing modified content to '{output_file}'")
            outfile.write(modified_content)
            print("Successfully wrote to new file")
    except FileNotFoundError:
        print(f"Error! The file '{input_file}' was not found. Please check the name and path")
in_file = input("Enter the name of the file to read from: ")
out_file = input("Enter the name of the file to write to: ")

modify_file_content(in_file, out_file)


    
