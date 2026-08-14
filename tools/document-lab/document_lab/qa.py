from __future__ import annotations

import re
from typing import Any

from document_lab.models import Finding


def run_structural_checks(document: dict, profile: dict[str, Any]) -> list[Finding]:
    checks = profile["checks"]
    findings: list[Finding] = []
    max_words = int(checks.get("max_words_per_slide", 90))
    require_visual = bool(checks.get("require_visual_element", True))
    placeholder_terms = checks.get(
        "placeholder_terms", ["lorem ipsum", "xxxx", "insert text", "placeholder"]
    )
    placeholder_pattern = re.compile(
        "|".join(re.escape(str(term)) for term in placeholder_terms), re.IGNORECASE
    )
    image_only_severity = str(checks.get("image_only_severity", "low"))

    for slide in document["slides"]:
        number = slide["number"]
        joined = " ".join(slide["text"])
        if not joined.strip() and slide["image_count"] == 0 and slide["shape_count"] == 0:
            findings.append(
                Finding("empty_slide", "high", "Slide has no detectable content", number)
            )
        elif not joined.strip():
            findings.append(
                Finding(
                    "image_only_slide",
                    image_only_severity,
                    "Slide has visual content but no extractable text",
                    number,
                    {
                        "images": slide["image_count"],
                        "shapes": slide["shape_count"],
                    },
                )
            )
        if slide["words"] > max_words:
            findings.append(
                Finding(
                    "text_density",
                    "medium",
                    f"Slide has {slide['words']} words; profile limit is {max_words}",
                    number,
                    {"words": slide["words"], "limit": max_words},
                )
            )
        if require_visual and slide["image_count"] == 0 and slide["shape_count"] <= 1:
            findings.append(
                Finding(
                    "visual_element",
                    "low",
                    "Slide has no detected image and little shape-based composition",
                    number,
                )
            )
        match = placeholder_pattern.search(joined)
        if match:
            findings.append(
                Finding(
                    "placeholder_text",
                    "high",
                    f"Possible placeholder text detected: {match.group(0)}",
                    number,
                )
            )

    min_slides = int(checks.get("min_slides", 1))
    max_slides = int(checks.get("max_slides", 30))
    count = document["slide_count"]
    if not min_slides <= count <= max_slides:
        findings.append(
            Finding(
                "slide_count",
                "medium",
                f"Deck has {count} slides; expected {min_slides}-{max_slides}",
                evidence={"count": count, "min": min_slides, "max": max_slides},
            )
        )
    return findings
