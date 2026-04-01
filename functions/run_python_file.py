import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working, file_path))
        valid_target_dir = os.path.commonpath([abs_working, target_file_path]) == abs_working
        if not valid_target_dir:
            return Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if os.path.isfile(target_file_path) == False:
            return Exception(f'Error: "{file_path}" does not exist or is not a regular file')
        if not file_path.endswith(".py"):
            return Exception(f'Error: "{file_path}" is not a Python file.')
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        #print(f"---COMMAND VARIABLE:| {command} |---")
        process = subprocess.run(command, capture_output=True, text=True, timeout=30,)
        output = ""        
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"
        if process.stdout is not None:
            output += f"STDOUT: {process.stdout}\n"
        if process.stderr is not None:
            output += f"STDERR: {process.stderr}\n"
        if process.stderr is None and process.stdout is None:
            output += "No output produced"
        return output
    except Exception as e:
        return f"Error: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name = "run_python_file",
    description="Finds and executes given python files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(type=types.Type.STRING,
                                      description="File path of the python file, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(type= types.Type.ARRAY,
                                 description="a list of additional optional command arguments to be passed with the function call",
                                 items=types.Schema(type=types.Type.STRING,
                                                    description="The individual items of the args array")
            ),
            
        },
    ),
)