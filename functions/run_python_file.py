
import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(absolute_working_directory, file_path))

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        valid_target_path = os.path.commonpath([absolute_working_directory, target_path]) == absolute_working_directory

        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not target_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args != None:
            command.extend(args)
        
        completeProcess = subprocess.run(command,
                                         cwd=working_directory,
                                         capture_output=True,
                                         text=True,
                                         timeout=30)
        
        result_list = []
        if completeProcess.returncode == 0:
            result_list.append("Process exited with code X")

        output = False
        if completeProcess.stdout != None:
            result_list.append(f"STDOUT: {completeProcess.stdout}")
            output = True
        
        if completeProcess.stderr != None:
            result_list.append(f"STDERR: {completeProcess.stderr}")
            output = True

        if not output:
            result_list.append("No output produced")

        return "\n".join(result_list)

    
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified python file relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The extra arguments to pass to when running the file.",
            ),
        },
    ),
)