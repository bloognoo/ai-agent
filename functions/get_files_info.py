import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_directory, directory))
        valid_target_dir = os.path.commonpath([abs_working_directory, target_dir]) == abs_working_directory
        if not valid_target_dir :
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        ldir = os.listdir(target_dir)
        lines = []
        for lfile in ldir:
            afile = target_dir+"/"+lfile
            lines.append(f"- {lfile}: file_size={os.path.getsize(afile)} bytes, is_dir={os.path.isdir(afile)}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"
