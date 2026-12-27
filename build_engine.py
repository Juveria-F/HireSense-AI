
import ast
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
APP_FILE = BASE_DIR / "app.py"
ENGINE_FILE = BASE_DIR / "engine.py"

if not APP_FILE.exists():
    raise FileNotFoundError("app.py was not found in this folder.")

source = APP_FILE.read_text(encoding="utf-8")
tree = ast.parse(source)

required_variables = {
    "SKILL_ALIASES",
    "JOB_ROLES",
    "JOB_CATEGORIES",
    "LEARNING_SUGGESTIONS",
}

required_functions = {
    "extract_text_from_pdf",
    "extract_skills",
    "detect_industries",
    "calculate_text_similarity",
    "calculate_match",
    "recommend_jobs",
    "generate_learning_suggestions",
    "generate_pdf_report",
}

selected = []

for node in tree.body:
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]

        names = {
            target.id
            for target in targets
            if isinstance(target, ast.Name)
        }

        if names.intersection(required_variables):
            selected.append(node)

    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        if node.name in required_functions:
            selected.append(node)

found_variables = set()
found_functions = set()

for node in selected:
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        found_variables.update(
            target.id for target in targets if isinstance(target, ast.Name)
        )
    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        found_functions.add(node.name)

missing = (required_variables - found_variables) | (
    required_functions - found_functions
)

if missing:
    raise RuntimeError(f"Could not extract: {sorted(missing)}")

imports = """
import re
import io
import html
from datetime import datetime

from PyPDF2 import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
)
"""

body = "\n\n\n".join(ast.unparse(node) for node in selected)

ENGINE_FILE.write_text(
    imports + "\n\n\n" + body + "\n",
    encoding="utf-8"
)

print("SUCCESS! engine.py has been created.")
print("Your original app.py has not been modified.")
