from __future__ import annotations

import unittest

from document_lab.qa import run_structural_checks


class QaTests(unittest.TestCase):
    def test_detects_density_and_placeholder(self) -> None:
        document = {
            "slide_count": 1,
            "slides": [
                {
                    "number": 1,
                    "text": ["XXXX", "one two three four"],
                    "words": 5,
                    "image_count": 0,
                    "shape_count": 1,
                }
            ],
        }
        profile = {
            "checks": {
                "min_slides": 2,
                "max_slides": 3,
                "max_words_per_slide": 3,
                "require_visual_element": True,
                "placeholder_terms": ["xxxx"],
            }
        }
        checks = {finding.check for finding in run_structural_checks(document, profile)}
        self.assertEqual(
            checks,
            {"text_density", "visual_element", "placeholder_text", "slide_count"},
        )

    def test_distinguishes_image_only_from_empty_slide(self) -> None:
        profile = {
            "checks": {
                "min_slides": 1,
                "max_slides": 2,
                "require_visual_element": True,
                "image_only_severity": "low",
            }
        }
        document = {
            "slide_count": 2,
            "slides": [
                {"number": 1, "text": [], "words": 0, "image_count": 1, "shape_count": 0},
                {"number": 2, "text": [], "words": 0, "image_count": 0, "shape_count": 0},
            ],
        }
        findings = run_structural_checks(document, profile)
        by_slide = {(finding.slide, finding.check) for finding in findings}
        self.assertIn((1, "image_only_slide"), by_slide)
        self.assertIn((2, "empty_slide"), by_slide)


if __name__ == "__main__":
    unittest.main()
