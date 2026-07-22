import io
from fpdf import FPDF

class SmartMedReport(FPDF):
    def header(self):
        # Draw a header color band
        self.set_fill_color(30, 58, 138)  # Hex #1E3A8A Dark Blue
        self.rect(0, 0, 210, 30, 'F')
        
        # Header text
        self.set_text_color(255, 255, 255)
        self.set_font('helvetica', 'B', 16)
        self.cell(0, 5, 'SmartMed Risk Prediction Platform', ln=True, align='C')
        self.set_font('helvetica', 'I', 10)
        self.cell(0, 5, 'Official Diagnostic Risk Report', ln=True, align='C')
        self.ln(10)
        
    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'SmartMed Platform - Unified Medical Risk Assessment | Page {self.page_no()}', 0, 0, 'C')

def generate_pdf_report(username: str, disease_name: str, input_data: dict, prediction_result: int, probability: float, timestamp: str) -> bytes:
    """
    Generates a professional A4 PDF report for the risk assessment using fpdf2.
    Returns:
        bytes: The PDF compiled as a byte stream.
    """
    # Create map for display title
    disease_titles = {
        "heart": "Heart Attack Risk",
        "diabetes": "Diabetes Lifestyle Risk",
        "migraine": "Migraine Predictor",
        "kidney": "Kidney Stone Risk",
        "thyroid": "Thyroid Endocrine Risk"
    }
    disease_display = disease_titles.get(disease_name.lower(), disease_name.replace("_", " ").title())

    pdf = SmartMedReport()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Text color back to dark Slate
    pdf.set_text_color(15, 23, 42)
    
    # 1. Metadata Block
    pdf.ln(5)
    pdf.set_font('helvetica', 'B', 12)
    pdf.cell(0, 10, 'Assessment Metadata', ln=True)
    pdf.set_font('helvetica', '', 10)
    pdf.cell(95, 8, f'Patient Username: {username}')
    pdf.cell(95, 8, f'Disease Evaluated: {disease_display}', ln=True)
    pdf.cell(95, 8, f'Report Timestamp: {timestamp}')
    pdf.cell(95, 8, 'Evaluation Method: Machine Learning (Random Forest)', ln=True)
    pdf.ln(5)
    
    # 2. Result Banner
    is_high_risk = (prediction_result == 1)
    if is_high_risk:
        pdf.set_fill_color(254, 226, 226)  # Light Red #FEE2E2
        pdf.set_text_color(153, 27, 27)    # Dark Red #991B1B
        result_text = "HIGH RISK DETECTED"
        desc_text = f"Warning: The predictive model indicates a high risk ({probability*100:.1f}% probability) of {disease_display.lower()} based on the clinical parameters provided. We advise immediate consultation with a qualified medical professional."
    else:
        pdf.set_fill_color(209, 250, 229)  # Light Green #D1FAE5
        pdf.set_text_color(6, 95, 70)      # Dark Green #065F46
        result_text = "NO SIGNIFICANT RISK DETECTED"
        desc_text = f"The predictive model indicates a low risk ({probability*100:.1f}% probability) of {disease_display.lower()} based on the clinical parameters provided. Maintain healthy lifestyle practices and regular check-ups."
        
    pdf.set_font('helvetica', 'B', 12)
    pdf.rect(10, pdf.get_y(), 190, 30)
    pdf.cell(0, 10, f"  {result_text}", ln=True, fill=True)
    pdf.set_font('helvetica', '', 10)
    pdf.multi_cell(0, 5, f"  {desc_text}", fill=True)
    pdf.ln(8)
    
    # Reset text color to slate
    pdf.set_text_color(15, 23, 42)
    
    # 3. Input Parameters Table
    pdf.set_font('helvetica', 'B', 12)
    pdf.cell(0, 10, 'Logged Clinical Inputs', ln=True)
    
    # Table Header
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_fill_color(241, 245, 249)  # Light Gray #F1F5F9
    pdf.cell(95, 8, '  Clinical Metric', border=1, fill=True)
    pdf.cell(95, 8, '  Recorded Value', border=1, ln=True, fill=True)
    
    # Table Rows
    pdf.set_font('helvetica', '', 10)
    fill = False
    for key, val in input_data.items():
        pdf.set_fill_color(248, 250, 252) if fill else pdf.set_fill_color(255, 255, 255)
        pdf.cell(95, 8, f"  {str(key)}", border=1, fill=True)
        pdf.cell(95, 8, f"  {str(val)}", border=1, ln=True, fill=True)
        fill = not fill
        
    pdf.ln(10)
    
    # 4. Strict Medical Disclaimer Banner
    pdf.set_fill_color(254, 249, 195)  # Light Yellow #FEF9C3
    pdf.set_text_color(133, 77, 14)    # Dark Yellow #854D0E
    pdf.rect(10, pdf.get_y(), 190, 35)
    pdf.set_font('helvetica', 'B', 9)
    pdf.cell(0, 8, "  IMPORTANT MEDICAL DISCLAIMER", ln=True, fill=True)
    pdf.set_font('helvetica', '', 8)
    disclaimer_text = (
        "This report is generated automatically by an artificial intelligence predictive model based on clinical statistics. "
        "It is intended solely for general informational and educational support. This report DOES NOT constitute professional "
        "medical advice, official medical diagnosis, treatment recommendations, or healthcare decisions. Under no circumstances "
        "should this prediction replace the evaluation, consult, or treatment of a licensed medical physician or healthcare provider. "
        "If you are experiencing any health symptoms or have concerns about your risk, please consult a medical practitioner immediately."
    )
    pdf.multi_cell(0, 4.5, disclaimer_text, fill=True)
    
    # Return binary PDF stream
    pdf_bytes = pdf.output()
    return bytes(pdf_bytes)
