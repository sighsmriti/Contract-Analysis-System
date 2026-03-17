import PyPDF2

def read_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""

        for page in pdf_reader.pages:
            text += page.extract_text()

        return text

    else:
        return uploaded_file.read().decode("utf-8")
