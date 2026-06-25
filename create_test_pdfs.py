from reportlab.pdfgen import canvas

# PDF 1
c = canvas.Canvas("sample_files/pdf1.pdf")
c.drawString(100, 750, "This is PDF 1")
c.save()

# PDF 2
c = canvas.Canvas("sample_files/pdf2.pdf")
c.drawString(100, 750, "This is PDF 2")
c.save()

print("Test PDFs created successfully!")