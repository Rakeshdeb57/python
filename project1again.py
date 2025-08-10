from PyPDF2 import PdfMerger

ALLPDF = ["1.pdf","2.pdf"]

OurMerger = PdfMerger()

for NewPDF in ALLPDF:
    OurMerger.append(NewPDF)

OurMerger.write("merge.pdf")
OurMerger.close()



# from PyPDF2 import PdfMerger
# import os

# ALLPDF = [
#     r"C:\path\to\1.pdf",
#     r"C:\path\to\2.pdf"
# ]
#
# OurMerger = PdfMerger()
#
# for NewPDF in ALLPDF:
#     if os.path.exists(NewPDF):
#         OurMerger.append(NewPDF)
#     else:
#         print(f"File not found: {NewPDF}")
#
# OurMerger.write(r"C:\path\to\merge.pdf")
# OurMerger.close()
#
# print("Merge complete!")
