from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

print(f'{get_file_content("calculator", "main.py")}')
print(f'{get_file_content("calculator", "pkg/calculator.py")}')
print(f'{get_file_content("calculator", "/bin/cat")}') # (this should return an error string)
print(f'{get_file_content("calculator", "pkg/does_not_exist.py")}') #  (this should return an error string)
# print(f"Result for current directory:\n{current}")
# bins = get_files_info("calculator", "pkg")
# print(f"Result for 'pkg' directory:\n{bins}")
# parent = get_files_info("calculator", "/bin")
# print(f"Result for '/bin' directory:\n{parent}")
# mainpy = get_files_info("calculator", "../")
# print(f"result for '../'directory:\n{mainpy}")

