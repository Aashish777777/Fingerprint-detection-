from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
import io

def generate_pdf(result):
    """
    Generates a PDF report from the analysis result.
    :param result: Dict containing prediction results (e.g., from /analyze endpoint)
    :return: BytesIO buffer containing the PDF
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=20,
        alignment=1  # Center
    )
    normal_style = styles['Normal']
    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontSize=10,
        textColor='red',
        spaceBefore=20
    )
    
    # Content
    story = []
    story.append(Paragraph("Fingerprint Health Analysis Report", title_style))
    story.append(Spacer(1, 0.5 * inch))
    
    # Add each result
    for key, value in result.items():
        story.append(Paragraph(f"<b>{key.capitalize()}:</b> {value}", normal_style))
        story.append(Spacer(1, 0.2 * inch))
    
    # Disclaimer
    disclaimer = """
    <b>Disclaimer:</b> This report provides hypothetical correlations based on fingerprint analysis for educational purposes only. 
    Predictions are not medical diagnoses. Consult a qualified healthcare professional for any health-related concerns. 
    Not intended for clinical use.
    """
    story.append(Paragraph(disclaimer, disclaimer_style))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer