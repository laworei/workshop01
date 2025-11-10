## Creates a python project scaffolder

import os
import sys
from pathlib import Path

TEMPLATE = [
    "cmd", "src/api", "src/db", "src/utils",
    "config", "tests"
]

def create_project(name):
    base = Path(name)
    for folder in TEMPLATE:
        path = base / folder
        path.mkdir(parents=True,exist_ok=True)
        (base / "Readme.md").write_text(f"# {name}\n")
        print("Project initialized successfully")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python project_scaffolder.py <project name>")
    else:
        create_project(sys.argv[1])
