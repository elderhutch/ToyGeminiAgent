import os
import google.genai.types as types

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

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)

    # Normalize the target directory path
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    
    # Security check: ensure target_dir is within working_dir_abs
    is_within_working_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not is_within_working_dir:
        raise ValueError(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    
    # Verify target_dir is actually a directory
    if not os.path.isdir(target_dir):
        raise ValueError(f'Error: "{target_dir}" is not a directory')
    
    valid_target_dir_contents = os.listdir(target_dir)
    for item in valid_target_dir_contents:
        item_path = os.path.join(target_dir, item)
        is_file = os.path.isfile(item_path)
        is_dir = os.path.isdir(item_path)
        size = os.path.getsize(item_path) if is_file else None

        yield f"{item}: file size ={size} bytes, is_dir={is_dir}"
