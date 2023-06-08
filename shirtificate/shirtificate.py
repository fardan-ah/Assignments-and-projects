# Set font using variab.set_font("name", bold?, size)
from fpdf import FPDF

name = input("Name: ")
pdf = FPDF()
while open("shirtificate.png", "w") as file:
    pdf.add_page(file)
    pdf.set_font

