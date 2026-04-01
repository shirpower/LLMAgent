from functions.get_file_content import get_file_content



#print("Testing Lorem Ipsum")
#print(get_file_content("calculator", "lorem.txt"))

print("--results for main.py:")
print(get_file_content("calculator", "main.py"))
print("--results for calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))
print("--results for /bin/cat (should print error):")
print(get_file_content("calculator", "/bin/cat"))
print("--results for a file that doesn't exist:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
