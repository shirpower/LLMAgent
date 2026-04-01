import os
from config import CHAR_LIMIT
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        abs_working = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working, file_path))
        valid_target = os.path.commonpath([abs_working, target_file_path]) == abs_working
        if not valid_target:
            return Exception(f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_file_path):
            return Exception(f'Error: File not found or is not a regular file: "{file_path}')
        with open(target_file_path, "r") as f:
            contents = f.read(CHAR_LIMIT)
            if f.read(1):
                contents += f'[...File "{file_path}" truncated at {CHAR_LIMIT} characters]'
        return contents
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_content",
    description="Get the contents of a specific file and print them",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(type=types.Type.STRING,
                                      description="File path of the file to return contents from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)