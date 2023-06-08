# Set font using variab.set_font("name", bold?, size)
from fpdf import FPDF

name = input("Name: ")
pdf = FPDF()
with open("shirtificate.png", "w") as file:
    pdf.add_page()
    pdf.set_font("helvetica", "B", 20)
    pdf.cell(40, 10, name)
    pdf.output("output.pdf")

