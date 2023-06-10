from fpdf import FPDF

""" A class which makes the background (shirt, title)"""
class PDF(FPDF):
    def header(self):
        # Add the shirt
        self.image("shirtificate.png","C", y=50 )
        # Set font
        self.set_font("helvetica", "B", 30)
        # Moving cursor to the right
        self.cell(80)
        # Printing title:
        self.cell(50, 30, "CS50 SHIRTIFICATE", border=0, align="c")


name = input("Name: ")
pdf = PDF()
pdf.add_page(format=(210, 297))
pdf.set_font("helvetica","B", 20)
pdf.cell(40, 10, name, centre=True)
pdf.output("shirtificate.pdf")

