import os
import sys

# Ensure project directory is in python path
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

import docx
from report_builder.doc_helper import (
    create_base_document, apply_bit_margins, set_page_number_type,
    configure_footer, configure_header
)
from report_builder.preliminaries import build_preliminaries
from report_builder.ch1_intro import build_chapter_1
from report_builder.ch2_lit_survey import build_chapter_2
from report_builder.ch3_req_eng import build_chapter_3
from report_builder.ch4_planning import build_chapter_4
from report_builder.ch5_design import build_chapter_5
from report_builder.ch6_impl import build_chapter_6
from report_builder.ch7_testing import build_chapter_7
from report_builder.ch8_results import build_chapter_8
from report_builder.ch9_conclusion import build_chapter_9
from report_builder.references_annexures import build_references_and_annexures

def generate_full_report():
    print("=" * 80)
    print("BANGALORE INSTITUTE OF TECHNOLOGY — MAJOR PROJECT PHASE II REPORT GENERATION")
    print("Project: INTELLIGENT CLOUD OUTAGE DETECTION AND PREDICTION SYSTEM")
    print("Academic Year: 2026–2027 | Course Code: BCS786 | Department of CS&E")
    print("=" * 80)

    assets_dir = os.path.join(PROJECT_DIR, "Report_Assets")
    output_docx = os.path.join(PROJECT_DIR, "Major_Project_Phase_II_Final_Report.docx")

    # Initialize Base Document
    print("[1/12] Initializing Document with BIT A4 Margins...")
    doc = create_base_document()

    # Preliminary Pages (Outer/Inner Title, Certificate, Plagiarism, Acknowledgements, Abstract, TOC, LOF, LOT)
    print("[2/12] Generating Preliminary Pages (Title, Certificate, Plagiarism, Ack, Abstract, TOC)...")
    build_preliminaries(doc, assets_dir)

    # Chapters Definition
    chapters = [
        ("Chapter 1: INTRODUCTION", build_chapter_1, True),
        ("Chapter 2: LITERATURE SURVEY", build_chapter_2, False),
        ("Chapter 3: REQUIREMENT ENGINEERING", lambda d: build_chapter_3(d, assets_dir), False),
        ("Chapter 4: PROJECT PLANNING", lambda d: build_chapter_4(d, assets_dir), False),
        ("Chapter 5: SYSTEM DESIGN", lambda d: build_chapter_5(d, assets_dir), False),
        ("Chapter 6: IMPLEMENTATION", lambda d: build_chapter_6(d, assets_dir), False),
        ("Chapter 7: TESTING", build_chapter_7, False),
        ("Chapter 8: RESULTS AND PERFORMANCE ANALYSIS", lambda d: build_chapter_8(d, assets_dir), False),
        ("Chapter 9: APPLICATIONS AND CONCLUSION", build_chapter_9, False)
    ]

    for idx, (title, builder_fn, is_first_chapter) in enumerate(chapters, start=3):
        print(f"[{idx}/12] Building {title}...")
        sec = doc.add_section()
        apply_bit_margins(sec)
        
        # Start Arabic numbering on Chapter 1; continue sequentially for subsequent chapters
        if is_first_chapter:
            set_page_number_type(sec, fmt="decimal", start=1)
        else:
            set_page_number_type(sec, fmt="decimal", start=None)

        # First page of chapter has NO header; subsequent pages have Project Title header
        sec.different_first_page_header_footer = True
        configure_header(sec.header)
        configure_footer(sec.footer)
        configure_footer(sec.first_page_footer)

        # Build chapter content
        builder_fn(doc)

    # References and Annexures (Annexure A: Glossary, B: Paper Publication, C: Competition Certificates)
    print("[12/12] Building References, Annexure A (Glossary), Annexure B, and Annexure C...")
    build_references_and_annexures(doc)

    # Save final report
    print(f"\nSaving final editable DOCX to:\n  {output_docx}")
    doc.save(output_docx)
    print("[SUCCESS] Major_Project_Phase_II_Final_Report.docx generated successfully!")

if __name__ == "__main__":
    generate_full_report()
