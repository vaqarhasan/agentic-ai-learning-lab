import fitz  # PyMuPDF

doc = fitz.open("pdf-files/sample.pdf")  # Open the PDF file
full_text = ""

for page in doc:
    full_text += page.get_text()

print(full_text)
