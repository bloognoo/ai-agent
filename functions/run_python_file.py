import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_directory, file_path))
        valid_target_file_path = os.path.commonpath([abs_working_directory, target_file_path]) == abs_working_directory
        if not valid_target_file_path :
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file_path.endswith("py") :
            return f'Error: "{file_path}" is not a Python file'
    
        command = ["python", target_file_path]
        if args :
            command.extend(args)

        result = subprocess.run(command, capture_output=True, timeout=30, text=True, cwd=abs_working_directory)
        
        res_string = ""
        if result.returncode :
            res_string += f"Process exited with code {result.returncode}\n"
        
        if not result.stdout and not result.stderr :
            res_string += f"No output produced\n"

        if result.stdout : 
            res_string += "STDOUT: " + result.stdout + "\n"

        if result.stderr :
            res_string += "STDERR: " + result.stderr + "\n"

        return res_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "required":["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path of the python file to run",
                },
                "args": {
                    "type":"array",
                    "description":"The args to pass to the python program",
                    "items":
                    {   
                        "type":"string",
                    },
                },
            },
        },
    },
}
