# Error Handling Lab

try:
    filename = input("Enter the filename: ")
    file = open(filename, "r")
    data = file.read()
    file.close()

    print("File content:\n")
    print(data)

except FileNotFoundError:
    print("Error: The file does not exist")
except PermissionError:
    print("Error: You don’t have permission to read this file")
except Exception as e:
    print("Something went wrong:", e)
