"""Describe the default string output of pytesseract."""

from PIL import Image

class TesseractNotFoundError(OSError): ...

def image_to_data(image: Image.Image, *, lang: str, timeout: int) -> str: ...
