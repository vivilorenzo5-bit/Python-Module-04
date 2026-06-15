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
        sys.stdout.write("Usage: ft_ancient_text.py <file>")
        return
    filename: str = sys.argv[1]

    sys.stdout.write("=== Cyber Archives Recovery ===\n")
    sys.stdout.write(f"Accesing file '{filename}'\n\n")

    file_ptr: IO[str] | None = None
    try:
        file_ptr = open(filename, "r")
        content: str = file_ptr.read()
        sys.stdout.write(f"{content}\n")
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return
    finally:
        if file_ptr is not None:
            file_ptr.close()
            sys.stdout.write(f"\nFile '{filename}' closed\n")
    sys.stdout.write("\nTransform data:\n")
    new_content: str = transform_data(content)
    sys.stdout.write(f"\n{new_content}")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    raw_input: str = sys.stdin.readline()
    output_filename: str = raw_input.strip()
    if not output_filename:
        sys.stdout.write("Not saving data.")
        return
    sys.stdout.write(f"Saving data to '{output_filename}'")
    out_ptr: IO[str] | None = None
    try:
        out_ptr = open(output_filename, "w")
        out_ptr.write(new_content)
        sys.stdout.write(f"Data saved in file '{output_filename}'.\n")
    except Exception as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{output_filename}': {e}\n")
        sys.stdout.write("Data not saved.\n")
        return
    finally:
        if out_ptr is not None:
            out_ptr.close()


if __name__ == "__main__":
    recover_ancient_text()
