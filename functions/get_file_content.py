

import os
from google.genai import types

MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(absolute_working_directory, file_path))

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        valid_target_path = os.path.commonpath([absolute_working_directory, target_path]) == absolute_working_directory

        if not valid_target_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        target_file = open(target_path)
        content = target_file.read(MAX_CHARS)

        if target_file.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return content
    
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists the contents of a specified file relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to list the content of, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)