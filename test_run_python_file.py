from functions.run_python_file import run_python_file

print("---Calculator usage instructions:")
print(run_python_file("calculator", "main.py"))
print("---Running Calculator with arbitrary test:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("---Running Calculator with tests.py;")
print(run_python_file("calculator", "tests.py"))
print("---Running a test outside of the working directory:")
print(run_python_file("calculator", "../main.py"))
print("---Running a test on a nonexistent file:")
print(run_python_file("calculator", "nonexistent.py"))
print("---Running a test on a non-Python file:")
print(run_python_file("calculator", "lorem.txt"))