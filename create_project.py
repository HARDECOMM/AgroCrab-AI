"""
=========================================================
Project Bootstrap Generator
Author : Haruna Adegoke
Purpose:
    Automatically create a complete Python project
    directory structure.

Usage:

python create_project.py

=========================================================
"""

from pathlib import Path

# =========================================================
# CHANGE THIS FOR EACH NEW PROJECT
# =========================================================

PROJECT_NAME = "AgroCrab"

# =========================================================

folders = [
    "coordinator",
    "shared",
    "tests",
]

files = [
    "app.py",
    "config.py",
    "requirements.txt",
    "README.md",
    ".env.example",
    ".gitignore",

    "coordinator/__init__.py",
    "coordinator/coordinator.py",
    "coordinator/parser.py",
    "coordinator/prompt.py",
    "coordinator/schema.py",

    "shared/models.py",
    "shared/logger.py",
    "shared/utils.py",

    "tests/test_coordinator.py",
]

# =========================================================

templates = {

    "README.md": f"""# {PROJECT_NAME}

Generated automatically.

Project Structure

{PROJECT_NAME}/

""",

    ".gitignore": """# Python
__pycache__/
*.pyc
*.pyo
*.pyd

# Virtual Environment
.venv/
venv/

# Environment Variables
.env

# IDE
.vscode/
.idea/

# Logs
logs/

# OS
.DS_Store
Thumbs.db
""",

    ".env.example": """GEMINI_API_KEY=YOUR_API_KEY
MODEL_NAME=gemini-2.5-flash
TEMPERATURE=0.2
""",

    "requirements.txt": """google-generativeai
python-dotenv
pydantic
rich
pytest
typing_extensions
""",

    "config.py": '''"""
Global Configuration
"""

from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gemini-2.5-flash"
)

TEMPERATURE = float(
    os.getenv(
        "TEMPERATURE",
        "0.2"
    )
)
''',

    "coordinator/__init__.py": '''"""
Coordinator Package
"""
''',

    "coordinator/coordinator.py": '''"""
Coordinator Agent
"""
''',

    "coordinator/parser.py": '''"""
JSON Parser
"""
''',

    "coordinator/prompt.py": '''"""
Prompt Templates
"""
''',

    "coordinator/schema.py": '''"""
Pydantic Schemas
"""
''',

    "shared/models.py": '''"""
Shared Models
"""
''',

    "shared/logger.py": '''"""
Logging Utilities
"""
''',

    "shared/utils.py": '''"""
Common Utility Functions
"""
''',

    "tests/test_coordinator.py": '''"""
Coordinator Tests
"""
''',

    "app.py": '''"""
Application Entry Point
"""

def main():
    print("AgroCrab Started Successfully")


if __name__ == "__main__":
    main()
'''
}

# =========================================================

project_root = Path(PROJECT_NAME)

project_root.mkdir(exist_ok=True)

print(f"\nCreating project: {PROJECT_NAME}")

# Create folders
for folder in folders:
    folder_path = project_root / folder
    folder_path.mkdir(parents=True, exist_ok=True)
    print(f"[Folder] {folder}")

# Create files
for file in files:

    file_path = project_root / file

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not file_path.exists():

        content = templates.get(file, "")

        file_path.write_text(
            content,
            encoding="utf-8"
        )

        print(f"[File] {file}")

print("\nProject created successfully!")
print(f"\nLocation:\n{project_root.resolve()}")