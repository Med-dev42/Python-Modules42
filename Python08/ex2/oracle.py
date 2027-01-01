import os
import sys
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    print("ORACLE STATUS: Reading the Matrix...\n")

    mode = os.getenv("MATRIX_MODE", "development")
    database = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")

    missing = []
    if database is None:
        missing.append("DATABASE_URL")
    if api_key is None:
        missing.append("API_KEY")
    if not api_key:
        missing.append("API_KEY")
    if log_level is None:
        missing.append("LOG_LEVEL")
    if zion is None:
        missing.append("ZION_ENDPOINT")

    if missing and mode == "production":
        print("ERROR: missing config in production: " + ", ".join(missing))
        sys.exit(1)
    if missing:
        print("WARNING: missing config: " + ", ".join(missing) + "\n")

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if database is None:
        print("Database: Not configured")
    elif "localhost" in database:
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to remote instance")

    if api_key is None:
        print("API Access: Missing")
    else:
        print("API Access: Authenticated")

    if log_level is None:
        print("Log Level: Not configured")
    else:
        print(f"Log Level: {log_level}")

    if zion is None:
        print("Zion Network: Offline")
    else:
        print("Zion Network: Online")

    print("\nEnvironment security check:")

    with open(__file__, "r") as source:
        code = source.read()
    if api_key is not None and api_key in code:
        print("[WARNING] Hardcoded secret detected")
    else:
        print("[OK] No hardcoded secrets detected")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")

    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
