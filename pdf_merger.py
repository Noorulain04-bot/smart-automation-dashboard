from PyPDF2 import PdfMerger

def merge_pdfs(pdf_files, output_file):
    merger = PdfMerger()

    for pdf in pdf_files:
        merger.append(pdf)

    merger.write(output_file)
    merger.close()

    return "PDFs merged successfully!"