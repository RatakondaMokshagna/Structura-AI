import fitz

def extract_text_from_pdf(uploaded_file) -> str:
    document = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    full_text = ""

    for page in document:
        full_text += page.get_text()

    return full_text