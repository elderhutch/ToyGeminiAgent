# Create tests that verify the functionality of the get_files_info function
import os
import unittest
from functions.get_files_info import get_files_info

test_cases = [
    ("calculator", "."),
    ("calculator", "pkg"),
    ("calculator", "/bin"),
    ("calculator", "../"),
]

for working_dir, directory in test_cases:
    try:
        print(f"\nTesting: get_files_info('{working_dir}', '{directory}')")
        for item in get_files_info(working_dir, directory):
            print(f"  {item}")
    except ValueError as e:
        print(f"  Error: {e}")


