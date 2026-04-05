from functions.write_file import write_file

file = "lorem.txt"
results = write_file("calculator", file, "wait, this isn't lorem ipsum")
print(f"Result for current file: {file}\n{results}\n")

file = "pkg/morelorem.txt"
results = write_file("calculator", file, "lorem ipsum dolor sit amet")
print(f"Result for current file: {file}\n{results}\n")

file = "/tmp/temp.txt"
results = write_file("calculator", file, "this should not be allowed")
print(f"Result for current file: {file}\n{results}\n")