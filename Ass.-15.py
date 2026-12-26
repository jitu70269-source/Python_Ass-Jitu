import csv
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Read CSV file
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    data = list(reader)

# Create PDF file
pdf = canvas.Canvas("report.pdf", pagesize=A4)

pdf.setFont("Helvetica-Bold", 16)
pdf.drawString(200, 800, "CSV Data Report")

y = 750
pdf.setFont("Helvetica", 12)

for row in data:
    pdf.drawString(50, y, " | ".join(row))
    y -= 25

pdf.save()

print("PDF report generated successfully!")