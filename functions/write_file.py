import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        abs_working = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working, file_path))
        valid_target_dir = os.path.commonpath([abs_working, target_file_path]) == abs_working
        if not valid_target_dir:
            return Exception(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(target_file_path) == True:
            return Exception(f'Error: Cannot write to "{file_path}" as it is a directory')
        os.makedirs(file_path, exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
    
schema_write_file = types.FunctionDeclaration(
    name = "write_file",
    description="Write given contents to a file, given the file is accessible from the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(type=types.Type.STRING,
                                      description="File path of the file to write contents to, relative to the working directory (default is the working directory itself)"
            ),
            "content": types.Schema(type=types.Type.STRING,
                                    description="The contents to write to the file"
            ),
        },
    ),
)