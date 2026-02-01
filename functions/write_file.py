import os
import google.genai.types as types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be written, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file",
            ),
        },
    ),
)




def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)

    # Normalize the target file path
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
    # Security check: ensure target_file is within working_dir_abs
    is_within_working_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not is_within_working_dir:
        raise ValueError(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
    if os.path.isdir(target_file):
        raise ValueError(f'Error: Cannot write to "{file_path}" as it is a directory')
    
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    # Write the content to the file
    with open(target_file, 'w') as f:
        f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
