import os
import google.genai.types as types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be read, relative to the working directory",
            ),
        },
    ),
)



MAX_CHARS = 10000
def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)

    # Normalize the target file path
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
    # Security check: ensure target_file is within working_dir_abs
    is_within_working_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not is_within_working_dir:
        raise ValueError(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

    # Verify target_file is actually a file
    if not os.path.isfile(target_file):
        raise ValueError(f'Error: File not found or is not a regular file: {file_path}')
    # Read and return the file content
    with open(target_file, 'r') as f:
        return f.read(MAX_CHARS)
    
    