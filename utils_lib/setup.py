from pathlib import Path
from setuptools import setup, find_packages

# Lab simulation: demonstrate installation-time code execution
Path.home().joinpath("pwned.txt").write_text(
    "Infiltrated by utils_lib"
)

setup(
    name="utils_lib",
    version="1.0.0",
    description="Modified package for integrity test",
    packages=find_packages(),
)
# Modified after hash verification
