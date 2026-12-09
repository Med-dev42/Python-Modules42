def secure_archive(name: str,
                   mode: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if mode == "r":
            with open(name, "r") as fd:
                return True, fd.read()
        elif mode == "w":
            with open(name, "w") as fd:
                fd.write(content)
            return True, "Content successfully written to file"
        else:
            return False, f"Invalid mode: '{mode}'"
    except OSError as e:
        return False, str(e)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/rsyslog.conf"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    ok, data = secure_archive("ancient_fragment.txt")
    print((ok, data))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_fragment.txt", "w", data))
