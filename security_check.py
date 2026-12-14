from pathlib import Path
import sys

# Approved dependencies for this lab
ALLOWED_DEPENDENCIES = {
    "./utils_lib"
}

requirements_file = Path("requirements.txt")

if not requirements_file.exists():
    print("ERROR: requirements.txt not found")
    sys.exit(1)

dependencies = [
    line.strip()
    for line in requirements_file.read_text().splitlines()
    if line.strip() and not line.strip().startswith("#")
]

unexpected = [
    dependency
    for dependency in dependencies
    if dependency not in ALLOWED_DEPENDENCIES
]

if unexpected:
    print("SECURITY ALERT: Unapproved dependencies detected!")
    for dependency in unexpected:
        print(f" - {dependency}")
    sys.exit(1)

print("SUCCESS: All dependencies are approved.")
