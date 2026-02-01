import os
import subprocess
import google.genai.types as types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to be executed, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the Python file",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)

    # Normalize the target file path
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
    # Security check: ensure target_file is within working_dir_abs
    is_within_working_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    if not is_within_working_dir:
        raise ValueError(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
    
    if os.path.isdir(target_file):
        raise ValueError(f'Error: Cannot read "{file_path}" as it is a directory')
    
    # Verify target_file is actually a file
    if not os.path.isfile(target_file):
        raise ValueError(f'Error: "{file_path}" does not exist or is not a regular file')

    # Only allow .py files to be executed
    if not target_file.endswith('.py'):
        raise ValueError(f'Error: "{file_path}" is not a Python file')

    if os.path.isfile(target_file) and target_file.endswith('.py'):
        # Prepare the command to run the Python file
        cmd = f'python "{target_file}"'
        if args:
            cmd += ' ' + ' '.join(args)
        
        # Execute the command and capture the output
        stream = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=30)
        
        if stream.returncode != 0:
            raise RuntimeError(f'Error: Process exited with code {stream.returncode}. STDERR: {stream.stderr}')
        
        output = stream.stdout
        error_output = stream.stderr
        
        return {
            "STDOUT": output if output else None,
            "STDERR": error_output if error_output else None
        }
