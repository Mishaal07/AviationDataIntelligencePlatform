
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_DIR / "src"

STEPS = [
    ("Clean data", SRC_DIR / "clean_data.py"),
    ("Load data into PostgreSQL", SRC_DIR / "load_data.py"),
]

for step_name, script_path in STEPS:
    print(f"\n{'=' * 50}")
    print(f"Starting: {step_name}")
    print("=" * 50)

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR,
    )

    if result.returncode != 0:
        print(f"\nPipeline failed during: {step_name}")
        sys.exit(result.returncode)

print("\nPipeline completed successfully!")
