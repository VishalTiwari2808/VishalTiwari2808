"""Semantic document matching powered by Sentence Transformers."""
from dataclasses import dataclass
from functools import lru_cache
from typing import Sequence
from sklearn.metrics.pairwise import cosine_similarity

DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

@dataclass(frozen=True)
class MatchResult:
    """Matching evidence; similarity is not a hiring probability."""
    similarity: float
    resume_skills: tuple[str, ...]
    job_skills: tuple[str, ...]
    matching_skills: tuple[str, ...]
    missing_skills: tuple[str, ...]

@lru_cache(maxsize=2)
def load_model(model_name: str = DEFAULT_MODEL):
    """Load and cache a sentence-transformer model."""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(model_name)

def semantic_similarity(resume_text: str, job_text: str, model_name: str = DEFAULT_MODEL) -> float:
    """Return cosine similarity for two non-empty documents."""
    if not resume_text.strip() or not job_text.strip():
        raise ValueError("Resume text and job description must both be non-empty.")
    model = load_model(model_name)
    vectors = model.encode(
        [resume_text.strip(), job_text.strip()],
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    score = float(cosine_similarity(vectors[0].reshape(1, -1), vectors[1].reshape(1, -1))[0, 0])
    return max(-1.0, min(1.0, score))

def build_match_result(similarity: float, resume_skills: Sequence[str], job_skills: Sequence[str]) -> MatchResult:
    """Combine a semantic score with explicit skill overlap."""
    resume_set, job_set = set(resume_skills), set(job_skills)
    return MatchResult(
        similarity=max(-1.0, min(1.0, float(similarity))),
        resume_skills=tuple(sorted(resume_set)),
        job_skills=tuple(sorted(job_set)),
        matching_skills=tuple(sorted(resume_set & job_set)),
        missing_skills=tuple(sorted(job_set - resume_set)),
    )
