from reportlab.pdfgen import canvas
from datetime import datetime

def generate_pdf(lat, lon, status):

    pdf = canvas.Canvas("outputs/report.pdf")

    pdf.setTitle("Vehicle Tracking Report")

    pdf.drawString(
        100,
        800,
        "IoT Vehicle Tracking Report"
    )

    pdf.drawString(
        100,
        760,
        f"Generated On: {datetime.now()}"
    )

    pdf.drawString(
        100,
        720,
        f"Latitude: {lat}"
    )

    pdf.drawString(
        100,
        690,
        f"Longitude: {lon}"
    )

    pdf.drawString(
        100,
        660,
        f"Status: {status}"
    )

    pdf.save()