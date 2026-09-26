---
name: lpbc_read-special-images
description: Inspect, tile, OCR, and reconcile unusually tall, wide, high-resolution, or text-dense images when whole-image scaling makes details unreliable. Use for long screenshots, panoramas, large diagrams, dense documents, tiny text, and images whose original dimensions or fine details must be preserved.
---

# Read Special Images

1. Locate the original image and read its true dimensions.
2. Tile when the aspect ratio is at least 2:1, either side exceeds 4096 pixels, total size exceeds 16 megapixels, or text remains unreadable.
3. Use vertical slices for long screenshots, horizontal slices for panoramas, and row-major grids for two-dimensional documents.
4. Use 10–15% overlap and write tiles plus a reading-order manifest under the task workspace.
5. Inspect every tile in order and record structure before merging.
6. Reconcile overlaps; repair cut text only when the complete version is visible and flag unresolved OCR conflicts.
7. Treat recurring sticky headers or application chrome separately from overlap duplicates.
8. Verify an overlap boundary and the final tile against the source.

Use native image inspection, cropping, and OCR where available. Inspect helper scripts before execution, keep source images read-only, and constrain output to the workspace.

Never invent unreadable content. Prefer smaller crops or another OCR engine over guessing. Distinguish transcription from summary and report unreadable regions.
