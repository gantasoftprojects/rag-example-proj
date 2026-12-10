from  pypdf import  PdfReader
def extract_text_from_pdf(filename:str) -> str:
    reader=PdfReader(filename) #python.pdf ---> 10 pages
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text +"\n"
    return full_text
# pdf --> PdfReader --> Read each page  --> extract text  --> Return complete text
print(extract_text_from_pdf("document.pdf"))