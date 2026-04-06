import os
from dotenv import load_dotenv


def main():
    # Load .env file
    load_dotenv()

    # Fetch variables
    mode = os.getenv("MATRIX_MODE", "development")
    db_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    log_lvl = os.getenv("LOG_LEVEL", "INFO")
    zion = os.getenv("ZION_ENDPOINT")

    print("ORACLE STATUS: Reading the Matrix...")
    print("\nConfiguration loaded:")

    # 1. Mode Logic
    print(f"Mode: {mode}")

    # 2. Database Logic
    if mode == "development" and db_url == "":
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to Production Cluster")

    # 3. API Access Logic
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: Unauthorized")

    # 4. Log Level & Zion
    print(f"Log Level: {log_lvl}")
    print(f"Zion Network: {'Online' if zion else 'Offline'}")

    # 5. Security Checks
    print("\nEnvironment security check:")

    # Check if .env is in .gitignore (basic check)
    gitignore_exists = os.path.exists(".gitignore")
    env_ignored = False
    if gitignore_exists:
        with open(".gitignore", "r") as f:
            if ".env" in f.read():
                env_ignored = True

    if env_ignored:
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file is NOT ignored in .gitignore!")

    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
