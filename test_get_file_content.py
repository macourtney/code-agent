from functions.get_file_content import get_file_content

file = "lorem.txt"
results = get_file_content("calculator", file)
print(f"Result for current file: {file}\n{results}\n")

file = "main.py"
results = get_file_content("calculator", file)
print(f"Result for current file: {file}\n{results}\n")

file = "pkg/calculator.py"
results = get_file_content("calculator", file)
print(f"Result for current file: {file}\n{results}\n")

file = "/bin/cat"
results = get_file_content("calculator", file)
print(f"Result for current file: {file}\n{results}\n")

file = "pkg/does_not_exist.py"
results = get_file_content("calculator", file)
print(f"Result for current file: {file}\n{results}\n")