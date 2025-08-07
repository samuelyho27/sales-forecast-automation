from fpdf import FPDF

def create_pdf_report(summary_text, output_path='sales_forecast_report.pdf'):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, "Weekly Sales Report\n\n" + summary_text)
    pdf.output(output_path)