
import PyPDF2

def read_pdf(file):
    reader = PyPDF2.PdfReader(file)
    return " ".join([p.extract_text() for p in reader.pages if p.extract_text()])
