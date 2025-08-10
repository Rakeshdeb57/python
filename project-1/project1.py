from PyPDF2 import PdfMerger

# List of PDF files to merge
pdf_files = [
    r"C:\Users\LENOVO\PycharmProjects\PythonProject\project-1\1.pdf",
    r"C:\Users\LENOVO\PycharmProjects\PythonProject\project-1\2.pdf"
]

# Create a PdfMerger object
merger = PdfMerger()

# Append each PDF file to the merger
for pdf_file in pdf_files:
    merger.append(pdf_file)  # You can pass the path directly

# Write the merged PDF to a new file
merger.write(r"C:\Users\LENOVO\PycharmProjects\PythonProject\project-1\combined_output.pdf")
merger.close()

print("PDFs merged successfully into combined_output.pdf")



# from PyPDF2 import PdfMerger
#
# ALLPDF = ["1.pdf","2.pdf"]
#
# OurMerger = PdfMerger()
#
# for NewPDF in ALLPDF:
#     OurMerger.append(NewPDF)
#
# OurMerger.write("merge.pdf")
# OurMerger.close()
