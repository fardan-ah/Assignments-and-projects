from fpdf import FPDF

""" A class which makes the background (shirt, title)"""
class PDF(FPDF):
    def header(self):
        # Add the shirt
        self.image("shirtificate.png", 10, 8, 33)


name = input("Name: ")
pdf = FPDF()
pdf.add_page()
pdf.set_font("helvetica","B", 20)
pdf.cell(40, 10, name)
pdf.output("shirtificate.pdf")

