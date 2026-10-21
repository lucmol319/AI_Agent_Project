"""
When executed directly (uv run test_get_files_info.py) it should run function calls and print their results
"""
from functions.get_files_info import get_files_info

def test() -> None:
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(result)
    print("")
    """
    Result for current directory:
    - main.py: file_size=719 bytes, is_dir=False
    - tests.py: file_size=1331 bytes, is_dir=False
    - pkg: file_size=44 bytes, is_dir=True
    """

    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    print(result)
    """
    Result for 'pkg' directory:
    - calculator.py: file_size=1721 bytes, is_dir=False
    - render.py: file_size=376 bytes, is_dir=False
    """

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(result)
    # Error: Cannot list "/bin" as it is outside the permitted working directory

    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(result)
    # Error: Cannot list "../" as it is outside the permitted working directory


if __name__ == "__main__":
    test()