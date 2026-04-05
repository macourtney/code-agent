from functions.get_files_info import get_files_info

results = get_files_info("calculator", ".")
print(f"Result for current directory\n{results}\n")

results = get_files_info("calculator", "pkg")
print(f"Result for 'pkg' directory\n{results}\n")

results = get_files_info("calculator", "/bin")
print(f"Result for '/bin' directory\n{results}\n")

results = get_files_info("calculator", "../")
print(f"Result for '../' directory\n{results}\n")