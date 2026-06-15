import sys
from typing import IO


def recover_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    filename: str = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accesing file '{filename}'")

    file_ptr: IO[str] | None = None
    try:
        file_ptr = open(filename, "r")
        content: str = file_ptr.read()
        print(content, end="")
    except Exception as e:
        print(f"Error opening file '{filename}': {e}")
        return
    finally:
        if file_ptr is not None:
            file_ptr.close()
            print(f"File '{filename}' closed")


if __name__ == "__main__":
    recover_ancient_text()
