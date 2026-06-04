from PyPDF2 import PdfWriter
def mergePDF(pdfs):
    merger = PdfWriter()

    for pdf in pdfs:
        merger.append(pdf)

    merger.write("merged-pdf.pdf")
    print("Your pdf is saved by name 'merged-pdf.pdf'")
    merger.close()


pdfs = []
print("Enter 'q' for Quite the process of providing pdfs")
while (pdf:=input("Enter PDF Name : ")) != "q":
    pdfs.append(pdf)

mergePDF(pdfs)

'''
from PyPDF2 import PdfReader, PdfWriter

def mergePDF(pdfs):
    merger = PdfWriter()

    for pdf in pdfs:
        try:
            reader = PdfReader(pdf)
            for page in reader.pages:
                merger.add_page(page)
        except FileNotFoundError:
            print(f"❌ File not found: {pdf}")
        except Exception as e:
            print(f"⚠️ Error while reading {pdf}: {e}")

    with open("merged-pdf.pdf", "wb") as output_file:
        merger.write(output_file)

    print("✅ Your PDF is saved as 'merged-pdf.pdf'")

pdfs = []
print("Enter 'q' to quit the process of providing PDFs.")
while (pdf := input("Enter PDF Name: ")) != "q":
    pdfs.append(pdf)

mergePDF(pdfs)




'''