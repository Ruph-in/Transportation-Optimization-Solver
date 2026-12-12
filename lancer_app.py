
import sys
import subprocess
from pathlib import Path


if __name__ == "__main__":

    racine = Path(__file__).resolve().parent

    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(racine / "app.py")
        ],
        cwd=racine,
        check=True
    )
