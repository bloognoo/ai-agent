import os

from config import MAX_CHARS

def get_file_content(working_directory:str, file_path:str) -> str:
    try:    
        abs_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        valid_target_file_path = os.path.commonpath([abs_working_directory, target_file_path]) == abs_working_directory
        if not valid_target_file_path :
            return f'Error: Cannot find "{target_file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{target_file_path}"'
        
        with open(target_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{target_file_path}" truncated as {MAX_CHARS} characters]'
            return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read file contents from a file path realative to the working directory",
        "parameters": {
            "type": "object",
            "required":["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file",
                },
            },
        },
    },
}
