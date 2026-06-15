def secure_archive(
        filename: str, mode: str, content: str = ""
        ) -> tuple[bool, str]:
    if mode not in ("r", "w"):
        return False, f"Invalid mode: '{mode}'. Only 'r' or 'w' are allowed."
    try:
        if mode == "r":
            with open(filename, "r") as file_ptr:
                return True, file_ptr.read()
        else:
            with open(filename, "w") as file_ptr:
                file_ptr.write(content)
                return True, "Content successfully written to file"
    except Exception as e:
        return False, str(e)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    status, resultado = secure_archive("/not/existing/file", "r")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(f"({status}, \"{resultado}\")\n")

    status, resultado = secure_archive("/etc/master.passwd", "r")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(f"({status}, \"{resultado}\")\n")

    texto_vault = (
        "[FRAGMENT 001] Digital preservation protocols established 2087\n"
        "[FRAGMENT 002] Knowledge must survive the entropy wars\n"
        "[FRAGMENT 003] Every byte saved is a victory against oblivion\n"
    )

    status, resultado = secure_archive("vault_test.txt", "r")
    resultado_linhas = resultado.replace("\n", "\\n")
    print("Using 'secure_archive' to read from a regular file:")
    print(f"({status}, \'{resultado_linhas}')\n")

    status, resultado = secure_archive("vault_test.txt", "w", texto_vault)
    print("Using 'secure_archive' to write previous content to a new file:")
    print(f"({status}, \'{resultado}')\n")
