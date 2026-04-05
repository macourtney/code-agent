

from functions.run_python_file import run_python_file

file = "main.py"
results = run_python_file("calculator", file)
print(f"Result of running: {file}\n{results}\n")

file = "main.py"
results = run_python_file("calculator", file, ["3 + 5"])
print(f"Result of running: {file}\n{results}\n")

file = "tests.py"
results = run_python_file("calculator", file)
print(f"Result of running: {file}\n{results}\n")

file = "../main.py"
results = run_python_file("calculator", file)
print(f"Result of running: {file}\n{results}\n")

file = "nonexistent.py"
results = run_python_file("calculator", file)
print(f"Result of running: {file}\n{results}\n")

file = "lorem.txt"
results = run_python_file("calculator", file)
print(f"Result of running: {file}\n{results}\n")