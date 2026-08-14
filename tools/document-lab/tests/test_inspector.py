from __future__ import annotations

import shutil
import unittest
import uuid
import os
import zipfile
from pathlib import Path

from document_lab.pptx_inspector import content_markdown, inspect_pptx


PRESENTATION = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldSz cx="12192000" cy="6858000"/>
</p:presentation>
"""

SLIDE = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
       xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
  <p:cSld><p:spTree><p:sp><p:txBody><a:p><a:r><a:t>Title</a:t></a:r></a:p>
  <a:p><a:r><a:t>Body text</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld>
</p:sld>
"""


class InspectorTests(unittest.TestCase):
    def test_extracts_slide_text_and_dimensions(self) -> None:
        output_root = Path(
            os.environ.get("DOCUMENT_LAB_OUTPUT", Path.cwd() / ".document-lab")
        )
        directory = output_root / "test-runtime" / uuid.uuid4().hex
        directory.mkdir(parents=True)
        try:
            path = directory / "sample.pptx"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("ppt/presentation.xml", PRESENTATION)
                archive.writestr("ppt/slides/slide1.xml", SLIDE)
            result = inspect_pptx(path)
        finally:
            shutil.rmtree(directory)

        self.assertEqual(result["slide_count"], 1)
        self.assertEqual(result["slides"][0]["title"], "Title")
        self.assertEqual(result["slide_size_emu"]["cx"], 12192000)
        self.assertIn("Body text", content_markdown(result))


if __name__ == "__main__":
    unittest.main()
