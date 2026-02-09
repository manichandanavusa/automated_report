from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import date
def read_data(filename):
    names = []
    scores = []
    with open(filename, 'r') as file:
        for line in file:
            name, score = line.strip().split(',')
            names.append(name)
            scores.append(int(score))
    return names, scores
def analyze_data(scores):
    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)
    return total, average, highest, lowest
def generate_pdf(names, scores, analysis):
    pdf = canvas.Canvas("Automated_Report.pdf", pagesize=A4)
    width, height = A4
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawCentredString(width / 2, height - 50, "Automated Data Analysis Report")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, height - 90, "Organization : CODTECH")
    pdf.drawString(50, height - 110, "Task : Automated Report Generation")
    pdf.drawString(50, height - 130, f"End Date : {date.today()}")
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, height - 170, "Name")
    pdf.drawString(300, height - 170, "Score")
    y = height - 190
    pdf.setFont("Helvetica", 12)
    for name, score in zip(names, scores):
        pdf.drawString(50, y, name)
        pdf.drawString(300, y, str(score))
        y -= 20
    total, average, highest, lowest = analysis
    y -= 20
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Analysis Summary")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y - 25, f"Total Score : {total}")
    pdf.drawString(50, y - 45, f"Average Score : {average:.2f}")
    pdf.drawString(50, y - 65, f"Highest Score : {highest}")
    pdf.drawString(50, y - 85, f"Lowest Score : {lowest}")
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawCentredString(width / 2, 30, "This report is automatically generated using Python")
    pdf.save()
if __name__ == "__main__":
    names, scores = read_data("data.txt")
    analysis = analyze_data(scores)
    generate_pdf(names, scores, analysis)
    print("PDF Report Generated Successfully!")
