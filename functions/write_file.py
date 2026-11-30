import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        valid_target_file_path = os.path.commonpath([abs_working_directory, target_file_path]) == abs_working_directory
        if not valid_target_file_path :
            return f'Error: Cannot find "{target_file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{target_file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        
        with open(target_file_path, "w") as f:
            if f.write(content) :
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
        
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write or overwrite files, their path relative to the working directory",
        "parameters": {
            "type": "object",
            "required":["file_path","content"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "path to save the file to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "the content that is written to file"
                },
            },
        },
    },
}
