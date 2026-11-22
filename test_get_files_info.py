from functions.get_files_info import get_files_info 

current = get_files_info("calculator", ".")
print(f"Result for current directory:\n{current}")
bins = get_files_info("calculator", "pkg")
print(f"Result for 'pkg' directory:\n{bins}")
parent = get_files_info("calculator", "/bin")
print(f"Result for '/bin' directory:\n{parent}")
mainpy = get_files_info("calculator", "../")
print(f"result for '../'directory:\n{mainpy}")
