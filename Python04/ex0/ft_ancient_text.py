import sys


def ft_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        filename = sys.argv[1]
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{filename}'")
        try:
            f = open(filename, "r")
        except OSError as e:
            print(f"Error opening file '{filename}': {e}")
        else:
            try:
                print("---\n")
                content = f.read()
                lines = content.split("\n")
                for i in range(len(lines) - 1):
                    print(lines[i])
                print("\n---")
            finally:
                f.close()
                print(f"File '{filename}' closed.")


if __name__ == "__main__":
    ft_ancient_text()
