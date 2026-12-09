import sys


def ft_stream_management() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
    else:
        filename = sys.argv[1]
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{filename}'")
        try:
            fd = open(filename, "r")
        except OSError as e:
            print(f"[STDERR] Error opening file '{filename}': {e}",
                  file=sys.stderr)
        else:
            try:
                print("---\n")
                content = fd.read()
                lines = content.split("\n")
                for i in range(len(lines) - 1):
                    print(lines[i])
                print("\n---")
            finally:
                fd.close()
                print(f"File '{filename}' closed.")
            print("\nTransform data:")
            print("---\n")
            for i in range(len(lines) - 1):
                print(f"{lines[i]}#")
            print("\n---")
            print("Enter new file name (or empty):", end=" ", flush=True)
            strnew = sys.stdin.readline().strip()
            if len(strnew) > 0:
                print(f"Saving data to '{strnew}'")
                try:
                    fd = open(strnew, "w")
                except OSError as e:
                    print(f"[STDERR] Error opening file '{strnew}': {e}",
                          file=sys.stderr)
                    print("Data not saved.")
                else:
                    try:
                        for i in range(len(lines) - 1):
                            print(f"{lines[i]}#", file=fd)
                        print(f"Data saved in file '{strnew}'.")
                    finally:
                        fd.close()
            else:
                print("Not saving data.")


if __name__ == "__main__":
    ft_stream_management()
