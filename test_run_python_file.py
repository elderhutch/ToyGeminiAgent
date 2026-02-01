from functions.run_python_file import run_python_file


""" run_python_file("calculator", "main.py") (should print the calculator's usage instructions)
run_python_file("calculator", "main.py", ["3 + 5"]) (should run the calculator... which gives a kinda nasty rendered result)
run_python_file("calculator", "tests.py") (should run the calculator's tests successfully)
run_python_file("calculator", "../main.py") (this should return an error)
run_python_file("calculator", "nonexistent.py") (this should return an error)
run_python_file("calculator", "lorem.txt") (this should return an error) """


test_cases = [
    ("calculator", "main.py"),
    ("calculator", "main.py", ["3 + 5"]),
    ("calculator", "tests.py"),
    ("calculator", "../main.py"),
    ("calculator", "nonexistent.py"),
    ("calculator", "lorem.txt"),
]

for working_dir, file_path, *args in test_cases:
    args = args[0] if args else None
    try:
        print(f"\nTesting: run_python_file('{working_dir}', '{file_path}', {args})")
        result = run_python_file(working_dir, file_path, args) if args else run_python_file(working_dir, file_path)
        print(f"  Result: {result}")
    except ValueError as e:
        print(f"  Error: {e}")