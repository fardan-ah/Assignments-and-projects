# Set font using variab.set_font("name", bold?, size)
from fpdf import FPDF

""" A class which makes the background (shirt, title) """
class PDF(FPDF):
    
name = input("Name: ")
pdf = FPDF()
pdf.add_page()
pdf.set_font("helvetica", 20)
pdf.cell(40, 10, name)
pdf.output("output.pdf")

