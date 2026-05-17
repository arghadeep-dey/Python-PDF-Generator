from fpdf import FPDF

pdf = FPDF(orientation='P', unit='mm', format="A4")

#Adding Pages in PDF
pdf.add_page()
pdf.set_font('Arial', 'B', size=12)
pdf.cell(w=0, h=12, txt="Hello There", align='L',ln=1, border=1)
pdf.set_font('Arial', 'B', size=12)
pdf.output('output.pdf')