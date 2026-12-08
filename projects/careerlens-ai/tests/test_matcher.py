"""Unit tests for deterministic parts of CareerLens AI."""
import unittest
from careerlens.matcher import build_match_result
from careerlens.parser import extract_pdf_text
from careerlens.skills import extract_skills


class SkillExtractionTests(unittest.TestCase):
    def test_extracts_known_skills_case_insensitively(self):
        self.assertEqual(
            extract_skills("Experienced with Python, PYTORCH and machine learning."),
            ["machine learning", "python", "pytorch"],
        )

    def test_does_not_match_python_inside_other_word(self):
        self.assertNotIn("python", extract_skills("I enjoy pythonic code patterns."))


class MatchResultTests(unittest.TestCase):
    def test_skill_overlap_and_gap(self):
        result = build_match_result(0.82, ["python", "git"], ["python", "docker"])
        self.assertEqual(result.similarity, 0.82)
        self.assertEqual(result.matching_skills, ("python",))
        self.assertEqual(result.missing_skills, ("docker",))

    def test_score_is_clamped(self):
        self.assertEqual(build_match_result(2.0, [], []).similarity, 1.0)


class PdfParserTests(unittest.TestCase):
    def test_rejects_empty_pdf(self):
        with self.assertRaises(ValueError):
            extract_pdf_text(b"")


if __name__ == "__main__":
    unittest.main()
