import fitz


def load_pdf(file_path):
    text = ""

    pdf_document = fitz.open(file_path)

    for page in pdf_document:
        text += page.get_text()

    return text