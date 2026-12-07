from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

# Create PDF
pdf = SimpleDocTemplate("first_report.pdf", pagesize=A4)

# Get default styles
styles = getSampleStyleSheet()

# PDF content
content = [Paragraph("Hello, ReportLab!", styles["Title"]), Paragraph("This is my first PDF generated using Python.", styles["Normal"])]

# Generate PDF
pdf.build(content)
