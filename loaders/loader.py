import os

from loaders.pdf_loader import load_pdf
from loaders.word_loader import load_word
from loaders.url_loader import load_url


def load_document(input_data):
    """
    Detects the input type and loads the document.

    Supported:
    - PDF
    - DOCX
    - Website URLs
    """

    # Website URL
    if input_data.startswith(("http://", "https://")):
        return load_url(input_data)

    # File Extension
    extension = os.path.splitext(input_data)[1].lower()

    loaders = {
        ".pdf": load_pdf,
        ".docx": load_word,
    }

    if extension in loaders:
        return loaders[extension](input_data)

    raise ValueError(
        f"Unsupported file type: '{extension}'. "
        "Supported types are: PDF, DOCX, Website URL."
    )