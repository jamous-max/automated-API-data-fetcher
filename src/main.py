# main.py
"""
Automated API Data Fetcher
Entry point of the application
"""

from launcher import run_pipeline
from config import CONFIG


def main():
    try:
        if CONFIG["flags"]["verbose"]:
            print("Starting Automated API Data Fetcher...")

        run_pipeline(CONFIG)

        if CONFIG["flags"]["verbose"]:
            print("Pipeline finished successfully.")

    except Exception as e:
        print("Pipeline failed.")
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
