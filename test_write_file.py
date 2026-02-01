from functions.get_file_content import get_file_content
from functions.write_file import write_file
import os


test_cases = [
    ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    ("calculator", "/tmp/temp.txt", "this should not be allowed"),
]

for working_dir, file_path, content in test_cases:
    try:
        print(f"\nTesting: write_file('{working_dir}', '{file_path}', '{content}')")
        result = write_file(working_dir, file_path, content)
        print(f"  Result: {result}")
    except ValueError as e:
        print(f"  Error: {e}")