"""Auditable keyword-based skill extraction."""
import re

SKILL_TERMS = (
    "python", "java", "javascript", "typescript", "c++", "machine learning",
    "deep learning", "natural language processing", "nlp", "computer vision",
    "pytorch", "tensorflow", "scikit-learn", "sql", "git", "docker",
    "kubernetes", "aws", "azure", "html", "css", "react", "node.js",
    "fastapi", "flask", "streamlit", "rest api", "data analysis",
    "data visualization", "robotics", "opencv", "linux",
)

def extract_skills(text: str) -> list[str]:
    """Return vocabulary terms found as case-insensitive whole phrases."""
    normalized = text.lower()
    found = []
    for skill in SKILL_TERMS:
        # Word boundaries prevent partial matches (for example, pythonic),
        # while allowing punctuation immediately after a skill phrase.
        pattern = rf"(?<!\w){re.escape(skill.lower())}(?!\w)"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))
