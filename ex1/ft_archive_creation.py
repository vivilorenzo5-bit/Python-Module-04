import sys
from typing import IO


def transform_data(content: str) -> str:
    if not content:
        return ""
    lines: list[str] = content.splitlines()
    transformed: str = "\n".join(f"{line}#" for line in lines) + "\n"
    return transformed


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
    print("Transform data:")
    new_content: str = transform_data(content)
    print(f"{new_content}", end="")
    output_filename: str = input("Enter new file name (or empty): ")
    if not output_filename:
        print("Not saving data.")
        return
    print(f"Saving data to '{output_filename}'")
    out_ptr: IO[str] | None = None
    try:
        out_ptr = open(output_filename, "w")
        out_ptr.write(new_content)
        print(f"Data saved in file '{output_filename}'.")
    except Exception as e:
        print(f"Error saving file '{output_filename}': {e}")
        return
    finally:
        if out_ptr is not None:
            out_ptr.close()


if __name__ == "__main__":
    recover_ancient_text()
