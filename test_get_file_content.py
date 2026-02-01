from functions.get_file_content import get_file_content
import os


test_cases = [
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py"),
]

for working_dir, file_path in test_cases:
    try:
        print(f"\nTesting: get_file_content('{working_dir}', '{file_path}')")
        content = get_file_content(working_dir, file_path)
        print(f"  Content: {content}")
    except ValueError as e:
        print(f"  Error: {e}")