from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree as ET


DRAWING_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PRESENTATION_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OFFICE_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


@dataclass(slots=True)
class SlideInfo:
    number: int
    title: str
    text: list[str]
    characters: int
    words: int
    image_count: int
    shape_count: int
    has_notes: bool


def _slide_number(name: str) -> int:
    match = re.search(r"slide(\d+)\.xml$", name)
    if not match:
        raise ValueError(f"Invalid slide entry: {name}")
    return int(match.group(1))


def _read_xml(archive: zipfile.ZipFile, name: str) -> ET.Element:
    return ET.fromstring(archive.read(name))


def _relationship_targets(
    archive: zipfile.ZipFile, slide_number: int
) -> dict[str, str]:
    rel_path = f"ppt/slides/_rels/slide{slide_number}.xml.rels"
    if rel_path not in archive.namelist():
        return {}
    root = _read_xml(archive, rel_path)
    return {
        node.attrib.get("Id", ""): node.attrib.get("Target", "")
        for node in root.findall(f"{{{REL_NS}}}Relationship")
    }


def inspect_pptx(path: Path) -> dict:
    if path.suffix.lower() != ".pptx":
        raise ValueError("The MVP inspector currently accepts .pptx files only")

    with zipfile.ZipFile(path) as archive:
        entries = set(archive.namelist())
        slide_entries = sorted(
            (
                name
                for name in entries
                if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)
            ),
            key=_slide_number,
        )
        slides: list[SlideInfo] = []

        for slide_entry in slide_entries:
            number = _slide_number(slide_entry)
            root = _read_xml(archive, slide_entry)
            texts = [
                (node.text or "").strip()
                for node in root.iter(f"{{{DRAWING_NS}}}t")
                if (node.text or "").strip()
            ]
            joined = " ".join(texts)
            rels = _relationship_targets(archive, number)
            image_count = sum(
                1
                for target in rels.values()
                if target.lower().split("?")[0].endswith(
                    (".png", ".jpg", ".jpeg", ".gif", ".svg", ".emf", ".wmf")
                )
            )
            notes_path = f"ppt/notesSlides/notesSlide{number}.xml"
            shape_count = len(root.findall(f".//{{{PRESENTATION_NS}}}sp"))
            slides.append(
                SlideInfo(
                    number=number,
                    title=texts[0] if texts else "",
                    text=texts,
                    characters=len(joined),
                    words=len(joined.split()),
                    image_count=image_count,
                    shape_count=shape_count,
                    has_notes=notes_path in entries,
                )
            )

        media = [name for name in entries if name.startswith("ppt/media/")]
        presentation = _read_xml(archive, "ppt/presentation.xml")
        slide_size = presentation.find(f"{{{PRESENTATION_NS}}}sldSz")
        dimensions = None
        if slide_size is not None:
            dimensions = {
                "cx": int(slide_size.attrib.get("cx", 0)),
                "cy": int(slide_size.attrib.get("cy", 0)),
            }

    return {
        "format": "pptx",
        "slide_count": len(slides),
        "media_count": len(media),
        "slide_size_emu": dimensions,
        "slides": [
            {
                "number": slide.number,
                "title": slide.title,
                "text": slide.text,
                "characters": slide.characters,
                "words": slide.words,
                "image_count": slide.image_count,
                "shape_count": slide.shape_count,
                "has_notes": slide.has_notes,
            }
            for slide in slides
        ],
    }


def content_markdown(document: dict) -> str:
    sections = []
    for slide in document["slides"]:
        title = slide["title"] or f"Slide {slide['number']}"
        body = "\n\n".join(slide["text"][1:])
        sections.append(f"# {title}\n\n{body}".rstrip())
    return "\n\n---\n\n".join(sections) + "\n"

