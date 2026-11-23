# Count the lines of code in a.py file given on the command line. 
# Skip blank lines and comments. Exit with a message for wrong arguments or a missing file.

import sys
# from pathlib import Path

def count_lines():
    command_line_args = sys.argv[0:]
    length = len(command_line_args)
    # actual_filename = Path(__file__).name
    code_lines = 0

    try:
        if length > 2:
            print("Error: Too many arguments. Please provide only one file name.")
            sys.exit(1)

        elif length == 1:
            print("Error: too few arguments.")
            sys.exit(1)
            

        filename = command_line_args[1]
        
        if not filename.endswith(".py"):
            print("file must end with .py")
            sys.exit(1)

        with open(filename) as file:
            for line in file:
                strip_line = line.strip()
                if strip_line and not strip_line.startswith("#"):
                    code_lines+=1

        print(f"Number of code line is: {code_lines}")        

    except IndexError:
        print("Error: No file specified. Please provide a file name as a command line argument.")
        sys.exit(1)
    except FileNotFoundError:
        print(f"Error: File '{command_line_args[1]}' not found. Please provide a valid file name.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


count_lines()
    