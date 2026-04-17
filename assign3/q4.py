input_file = input("Enter input filename: ")
output_file = input("Enter output filename: ")

try:
    with open(input_file, "r") as src:
        content = src.read()
    
    if open(output_file, "r"):  
        raise FileExistsError("Output file already exists!")
    
    with open(output_file, "w") as dest:
        dest.write(content)
    print("File copied successfully!")
    
except FileNotFoundError:
    print("Error: Input file does not exist!")
except FileExistsError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")