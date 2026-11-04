import os
import sys
from fpdf import FPDF

class AcademicPaperPDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 9)
        self.set_text_color(100, 116, 139)
        self.cell(0, 10, 'IEEE Conference Paper - Cloud Outage Prediction & Dual-Twin Architecture', border=False, new_x="LMARGIN", new_y="NEXT", align='C')
        self.set_draw_color(203, 213, 225)
        self.line(10, 18, 200, 18)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(148, 163, 184)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

def sanitize_text(s):
    replacements = {
        "—": "--", "–": "-", "“": '"', "”": '"', "’": "'", "‘": "'",
        "≥": ">=", "≤": "<=", "±": "+/-", "×": "x", "°": " deg",
        "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "∈": "in",
        "★": "*", "🛡️": "", "⚡": "", "🔮": "", "📊": "", "🚨": "", "🖥️": "",
        "🤖": "", "📈": "", "📉": "", "📜": "", "⚙️": "", "💡": "", "🚀": "", "✅": "", "❌": "", "📥": "", "📄": "", "💚": "", "💥": "", "🐢": ""
    }
    for orig, rep in replacements.items():
        s = s.replace(orig, rep)
    # Filter any remaining non-ascii / non-latin1 characters
    return s.encode('latin-1', 'ignore').decode('latin-1')

def create_paper_pdf(md_path, pdf_path):
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found.")
        return

    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    pdf = AcademicPaperPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    for line in lines:
        raw_text = line.strip()
        if not raw_text:
            pdf.ln(3)
            continue

        text = sanitize_text(raw_text)

        if text.startswith("# "):
            pdf.set_font("Helvetica", "B", 16)
            pdf.set_text_color(15, 23, 42)
            pdf.multi_cell(0, 8, text[2:], align="C")
            pdf.ln(4)
        elif text.startswith("## "):
            pdf.set_font("Helvetica", "B", 12)
            pdf.set_text_color(30, 41, 59)
            pdf.multi_cell(0, 7, text[3:])
            pdf.ln(2)
        elif text.startswith("### "):
            pdf.set_font("Helvetica", "B", 10)
            pdf.set_text_color(51, 65, 85)
            pdf.multi_cell(0, 6, text[4:])
            pdf.ln(1)
        elif text.startswith("Keywords") or text.startswith("**Keywords**"):
            clean_kw = text.replace("**", "")
            pdf.set_font("Helvetica", "BI", 9)
            pdf.set_text_color(71, 85, 105)
            pdf.multi_cell(0, 5, clean_kw)
            pdf.ln(3)
        elif text.startswith("|"):
            pdf.set_font("Courier", "", 7)
            pdf.set_text_color(30, 41, 59)
            pdf.cell(0, 4, text[:90], new_x="LMARGIN", new_y="NEXT")
        elif text.startswith("```"):
            continue
        else:
            clean_text = text.replace("**", "").replace("*", "").replace("`", "")
            pdf.set_font("Helvetica", "", 9)
            pdf.set_text_color(51, 65, 85)
            pdf.multi_cell(0, 5, clean_text)
            pdf.ln(1)

    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    pdf.output(pdf_path)
    print(f"[SUCCESS] Research paper PDF created at: {pdf_path}")

if __name__ == "__main__":
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    md = os.path.join(base_dir, 'docs', 'RESEARCH_PAPER.md')
    pdf = os.path.join(base_dir, 'docs', 'RESEARCH_PAPER.pdf')
    create_paper_pdf(md, pdf)
