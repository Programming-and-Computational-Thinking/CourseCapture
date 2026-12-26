"""Read local captures one page at a time and retain compact previews."""

import csv
from io import BytesIO, StringIO
from threading import Lock

import pypdfium2 as pdfium
import pytesseract
from PIL import Image

from coursecapture.model import Page, Word

# PDFium calls must not overlap across Streamlit sessions.
_PDF_LOCK = Lock()


def read_words(tsv: str) -> list[Word]:
    """Return word boxes, ignoring Tesseract's block and line records."""
    rows = csv.DictReader(StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE)
    return [
        Word(
            row["text"].strip(),
            int(row["left"]),
            int(row["top"]),
            int(row["width"]),
            int(row["height"]),
        )
        for row in rows
        if row["level"] == "5" and row["text"].strip()
    ]


def _recognize(image: Image.Image, number: int) -> tuple[Page, bytes]:
    """Return positioned text at full resolution and a smaller source image."""
    tsv: str = pytesseract.image_to_data(image, lang="deu+eng", timeout=60)
    page = Page(number, image.width, image.height, read_words(tsv))
    image.thumbnail((2000, 5000))
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return page, buffer.getvalue()


def scan(data: bytes, name: str) -> tuple[list[Page], list[bytes]]:
    """Return pages and corresponding previews for a PDF or PNG.

    Raises:
        ValueError: If the input or OCR engine cannot be used.

    """
    try:
        if name.lower().endswith(".png"):
            with Image.open(BytesIO(data), formats=["PNG"]) as source:
                page, preview = _recognize(source.convert("RGB"), 1)
                return [page], [preview]
        pages: list[Page] = []
        previews: list[bytes] = []
        with _PDF_LOCK, pdfium.PdfDocument(data) as document:
            for number, source_page in enumerate(document, 1):
                bitmap = source_page.render(scale=450 / 72)
                try:
                    image = bitmap.to_pil().convert("RGB")
                finally:
                    _ = bitmap.close()
                    _ = source_page.close()
                page, preview = _recognize(image, number)
                pages.append(page)
                previews.append(preview)
        return pages, previews
    except pdfium.PdfiumError as error:
        raise ValueError("PDF nicht lesbar. Bitte Datei prüfen.") from error
    except (pytesseract.TesseractNotFoundError, RuntimeError) as error:
        raise ValueError(
            "Texterkennung fehlgeschlagen. Tesseract und Sprachdaten (deu, eng) prüfen."
        ) from error
    except (OSError, Image.DecompressionBombError, ValueError) as error:
        raise ValueError("Aufnahme nicht lesbar. Bitte PDF oder PNG prüfen.") from error
