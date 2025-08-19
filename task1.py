# File Read and Write Challenge

try:
    # open the input file
    file = open("input.txt", "r")
    content = file.read()
    file.close()

    # modify the content
    upper_text = content.upper()
    words = content.split()
    word_count = len(words)

    # write the new content to output.txt
    file = open("output.txt", "w")
    file.write("Modified Text:\n")
    file.write(upper_text + "\n")
    file.write("Word Count: " + str(word_count))
    file.close()

    print("File processed successfully, check output.txt")

except FileNotFoundError:
    print("Error: input.txt file not found")
