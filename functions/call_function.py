import google.genai.types as types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file
from functions.get_file_content import get_file_content, schema_get_file_content

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_run_python_file, schema_write_file, schema_get_file_content],
)

function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "run_python_file": run_python_file,
    "write_file": write_file,
    # etc.
}


def call_function(function_call, verbose=False):
    func_name = function_call.name or ""
    func_args = function_call.args

    if func_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=func_name,
                    response={"error": f"Unknown function: {func_name}"},
                )
            ],
        )

    func = function_map[func_name]
    func_args = dict(func_args) if func_args else {}
    func_args['working_directory'] = './calculator'  # Inject working directory

    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    result = func(**func_args)

    if verbose:
        print(f"Function '{func_name}' returned: {result}")

    # Convert generators to lists for JSON serialization
    if hasattr(result, '__iter__') and hasattr(result, '__next__'):
        result = list(result)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=func_name,
                response={"result": result},
            )
        ],
    )