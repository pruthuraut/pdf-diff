"""
Create sample test PDFs for VDE testing.
"""

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
import os

# Create test_data directory if it doesn't exist
os.makedirs('test_data', exist_ok=True)

def create_text_test_pdfs():
    """Create simple text-based test PDFs."""
    
    # Baseline PDF
    c = canvas.Canvas("test_data/text_baseline.pdf", pagesize=letter)
    c.setFont("Helvetica", 12)
    
    c.drawString(1*inch, 10*inch, "Sample Document - Version 1")
    c.drawString(1*inch, 9.5*inch, "This is the original text that will remain unchanged.")
    c.drawString(1*inch, 9*inch, "This line will be deleted in the revised version.")
    c.drawString(1*inch, 8.5*inch, "Another paragraph of text.")
    c.drawString(1*inch, 8*inch, "The word 'original' will be changed to 'modified'.")
    
    c.showPage()
    c.save()
    print("Created: test_data/text_baseline.pdf")
    
    # Revised PDF
    c = canvas.Canvas("test_data/text_revised.pdf", pagesize=letter)
    c.setFont("Helvetica", 12)
    
    c.drawString(1*inch, 10*inch, "Sample Document - Version 2")
    c.drawString(1*inch, 9.5*inch, "This is the original text that will remain unchanged.")
    c.drawString(1*inch, 9*inch, "This is a new line added in the revised version.")
    c.drawString(1*inch, 8.5*inch, "Another paragraph of text.")
    c.drawString(1*inch, 8*inch, "The word 'modified' will be changed to 'modified'.")
    
    c.showPage()
    c.save()
    print("Created: test_data/text_revised.pdf")


def create_diagram_test_pdfs():
    """Create diagram-based test PDFs."""
    
    # Baseline PDF
    c = canvas.Canvas("test_data/diagram_baseline.pdf", pagesize=letter)
    
    # Title
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, 10*inch, "Flowchart - Original")
    
    # Draw a simple flowchart
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0.9, 0.9, 0.9)
    
    # Box 1
    c.rect(2*inch, 8*inch, 2*inch, 0.5*inch, fill=1)
    c.setFont("Helvetica", 10)
    c.drawString(2.5*inch, 8.2*inch, "Start")
    
    # Arrow
    c.line(3*inch, 8*inch, 3*inch, 7.5*inch)
    
    # Box 2
    c.rect(2*inch, 7*inch, 2*inch, 0.5*inch, fill=1)
    c.drawString(2.3*inch, 7.2*inch, "Process Data")
    
    # Arrow
    c.line(3*inch, 7*inch, 3*inch, 6.5*inch)
    
    # Box 3
    c.rect(2*inch, 6*inch, 2*inch, 0.5*inch, fill=1)
    c.drawString(2.7*inch, 6.2*inch, "End")
    
    c.showPage()
    c.save()
    print("Created: test_data/diagram_baseline.pdf")
    
    # Revised PDF with changes
    c = canvas.Canvas("test_data/diagram_revised.pdf", pagesize=letter)
    
    # Title
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, 10*inch, "Flowchart - Revised")
    
    # Draw modified flowchart
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0.9, 0.9, 0.9)
    
    # Box 1 (same)
    c.rect(2*inch, 8*inch, 2*inch, 0.5*inch, fill=1)
    c.setFont("Helvetica", 10)
    c.drawString(2.5*inch, 8.2*inch, "Start")
    
    # Arrow
    c.line(3*inch, 8*inch, 3*inch, 7.5*inch)
    
    # Box 2 (modified - different size and position)
    c.rect(1.5*inch, 7*inch, 3*inch, 0.5*inch, fill=1)
    c.drawString(2*inch, 7.2*inch, "Process and Validate Data")
    
    # Arrow
    c.line(3*inch, 7*inch, 3*inch, 6.5*inch)
    
    # NEW Box (decision diamond)
    c.setFillColorRGB(1, 1, 0.8)
    c.rect(2*inch, 5.5*inch, 2*inch, 0.5*inch, fill=1)
    c.drawString(2.5*inch, 5.7*inch, "Valid?")
    
    # Arrow
    c.line(3*inch, 5.5*inch, 3*inch, 5*inch)
    
    # Box 3 (same position but different)
    c.setFillColorRGB(0.9, 0.9, 0.9)
    c.rect(2*inch, 4.5*inch, 2*inch, 0.5*inch, fill=1)
    c.drawString(2.7*inch, 4.7*inch, "End")
    
    c.showPage()
    c.save()
    print("Created: test_data/diagram_revised.pdf")


def create_mixed_test_pdfs():
    """Create mixed content test PDFs."""
    
    # Baseline PDF
    c = canvas.Canvas("test_data/mixed_baseline.pdf", pagesize=letter)
    
    # Text section
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, 10*inch, "Technical Report - Version 1.0")
    
    c.setFont("Helvetica", 11)
    c.drawString(1*inch, 9.5*inch, "This report describes the system architecture.")
    c.drawString(1*inch, 9.2*inch, "The following diagram shows the data flow:")
    
    # Diagram section
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0.8, 0.8, 1)
    
    c.rect(1*inch, 7.5*inch, 1.5*inch, 0.8*inch, fill=1)
    c.setFont("Helvetica", 9)
    c.drawString(1.3*inch, 7.8*inch, "Input")
    
    c.line(2.5*inch, 7.9*inch, 3.5*inch, 7.9*inch)
    c.drawString(2.7*inch, 8*inch, "->")
    
    c.rect(3.5*inch, 7.5*inch, 1.5*inch, 0.8*inch, fill=1)
    c.drawString(3.8*inch, 7.8*inch, "Output")
    
    # More text
    c.setFont("Helvetica", 11)
    c.drawString(1*inch, 6.5*inch, "Conclusion: The system works as expected.")
    
    c.showPage()
    c.save()
    print("Created: test_data/mixed_baseline.pdf")
    
    # Revised PDF
    c = canvas.Canvas("test_data/mixed_revised.pdf", pagesize=letter)
    
    # Text section (modified)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(1*inch, 10*inch, "Technical Report - Version 2.0")
    
    c.setFont("Helvetica", 11)
    c.drawString(1*inch, 9.5*inch, "This report describes the enhanced system architecture.")
    c.drawString(1*inch, 9.2*inch, "The following diagram shows the improved data flow:")
    
    # Diagram section (modified)
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0.8, 0.8, 1)
    
    c.rect(1*inch, 7.5*inch, 1.5*inch, 0.8*inch, fill=1)
    c.setFont("Helvetica", 9)
    c.drawString(1.3*inch, 7.8*inch, "Input")
    
    c.line(2.5*inch, 7.9*inch, 3*inch, 7.9*inch)
    c.drawString(2.7*inch, 8*inch, "->")
    
    # NEW middle box
    c.setFillColorRGB(1, 0.9, 0.8)
    c.rect(3*inch, 7.5*inch, 1.5*inch, 0.8*inch, fill=1)
    c.drawString(3.2*inch, 7.8*inch, "Process")
    
    c.line(4.5*inch, 7.9*inch, 5*inch, 7.9*inch)
    c.drawString(4.7*inch, 8*inch, "->")
    
    c.setFillColorRGB(0.8, 0.8, 1)
    c.rect(5*inch, 7.5*inch, 1.5*inch, 0.8*inch, fill=1)
    c.drawString(5.3*inch, 7.8*inch, "Output")
    
    # More text (modified)
    c.setFont("Helvetica", 11)
    c.drawString(1*inch, 6.5*inch, "Conclusion: The enhanced system shows significant improvement.")
    c.drawString(1*inch, 6.2*inch, "Future work will focus on optimization.")
    
    c.showPage()
    c.save()
    print("Created: test_data/mixed_revised.pdf")


if __name__ == "__main__":
    print("Creating test PDFs...")
    print()
    
    create_text_test_pdfs()
    print()
    
    create_diagram_test_pdfs()
    print()
    
    create_mixed_test_pdfs()
    print()
    
    print("All test PDFs created successfully!")
    print("Test files are in the test_data/ directory")
