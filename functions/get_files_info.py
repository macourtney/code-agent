

import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_working_directory, directory))
        if not os.path.isdir(target_dir):
            return f'Error: "{target_dir}" is not a directory'
        # Will be True or False
        valid_target_dir = os.path.commonpath([absolute_working_directory, target_dir]) == absolute_working_directory

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        target_contents = os.listdir(target_dir)
        items = []

        for file in target_contents:
            full_file_path = os.path.join(target_dir, file)
            file_size = os.path.getsize(full_file_path)
            is_directory = os.path.isdir(full_file_path)
            items.append(f"  - {file}: file_size={file_size} bytes, is_dir={is_directory}")
        
        return "\n".join(items)

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)