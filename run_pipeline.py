
"""
Master execution script for Bluestock Mutual Fund Analytics.
Runs data cleaning, database creation, loading and verification.
"""

import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    "notebooks/data_cleaning.py",
    "create_database.py",
    "load_database.py",
    "scripts/verify_database.py"
]


def main():
    """Execute all pipeline stages in order."""

    for script in SCRIPTS:
        script_path = PROJECT_DIR / script

        print(f"\nRunning: {script}")

        if not script_path.exists():
            raise FileNotFoundError(f"Missing file: {script_path}")

        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=PROJECT_DIR,
            check=True
        )

        print(f"Completed: {script}")

    print("\nPIPELINE COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
