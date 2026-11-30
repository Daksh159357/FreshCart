import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_border(cell, **kwargs):
    """
    kwargs: top, bottom, left, right
    values: dict(sz=12, val='single', color='1B5E20')
    """
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        edge_data = kwargs.get(edge)
        if edge_data:
            tag = 'w:{}'.format(edge)
            element = OxmlElement(tag)
            element.set(qn('w:val'), edge_data.get('val', 'single'))
            element.set(qn('w:sz'), str(edge_data.get('sz', 4)))
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), edge_data.get('color', 'auto'))
            tcBorders.append(element)
    tcPr.append(tcBorders)

def add_callout(doc, title, text, bg_hex='E8F5E9', border_hex='1B5E20'):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, bg_hex)
    set_cell_border(cell, left=dict(sz=24, val='single', color=border_hex),
                          top=dict(val='none'), bottom=dict(val='none'), right=dict(val='none'))
    set_cell_margins(cell, top=140, bottom=140, left=200, right=150)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r_t = p.add_run(f"{title}: ")
    r_t.bold = True
    r_t.font.name = 'Arial'
    r_t.font.size = Pt(10)
    r_t.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    r_c = p.add_run(text)
    r_c.font.name = 'Arial'
    r_c.font.size = Pt(9.5)
    r_c.font.color.rgb = RGBColor(0x19, 0x1C, 0x19)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_table(tbl, col_widths, headers, data, header_bg='1B5E20', alt_bg='F4FBF4'):
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = Inches(col_widths[i])
        set_cell_background(hdr_cells[i], header_bg)
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=140, right=140)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(title)
        run.bold = True
        run.font.name = 'Arial'
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row = tbl.add_row()
        bg = alt_bg if r_idx % 2 == 1 else 'FFFFFF'
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = Inches(col_widths[c_idx])
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
            set_cell_border(cell, bottom=dict(sz=4, val='single', color='E0E0E0'),
                                  top=dict(sz=4, val='single', color='E0E0E0'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(str(val))
            run.font.name = 'Arial'
            run.font.size = Pt(9)
            run.font.color.rgb = RGBColor(0x19, 0x1C, 0x19)

def build_report():
    doc = Document()

    # 1. Page Margins (Standard 1 inch)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        # Header / Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Ahmedabad Institute of Technology | DBMS Project Report")
        hrun.font.name = 'Arial'
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(0x72, 0x79, 0x71)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("FreshCart — Grocery Buying & Real-Time Inventory Management System • Page ")
        frun.font.name = 'Arial'
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(0x72, 0x79, 0x71)
        f_num = fp.add_run("GTU / AIT Submission")
        f_num.font.name = 'Arial'
        f_num.font.size = Pt(8.5)

    # -------------------------------------------------------------
    # COVER / TITLE PAGE
    # -------------------------------------------------------------
    if os.path.exists('docs/report_assets/ait_header.png'):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(12)
        doc.add_picture('docs/report_assets/ait_header.png', width=Inches(6.2))
        p_logo.paragraph_format.space_after = Pt(16)

    # Subtitle
    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_course = p_course.add_run("A PROJECT REPORT ON\nDATABASE MANAGEMENT SYSTEM (DBMS)")
    r_course.bold = True
    r_course.font.name = 'Arial'
    r_course.font.size = Pt(13)
    r_course.font.color.rgb = RGBColor(0x02, 0x77, 0xBD)
    p_course.paragraph_format.space_after = Pt(8)

    # Project Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("FreshCart — Grocery Buying App & Real-Time Cloud Inventory System")
    r_title.bold = True
    r_title.font.name = 'Arial'
    r_title.font.size = Pt(20)
    r_title.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    p_title.paragraph_format.space_after = Pt(6)

    p_tag = doc.add_paragraph()
    p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tag = p_tag.add_run("Production-Grade Android Architecture with Indian Rupee (₹) Currency,\nReactive Cloud Database Synchronization, and WCAG 2.1 AA Accessibility")
    r_tag.italic = True
    r_tag.font.name = 'Arial'
    r_tag.font.size = Pt(10.5)
    r_tag.font.color.rgb = RGBColor(0x43, 0x48, 0x43)
    p_tag.paragraph_format.space_after = Pt(22)

    # Submitted to section
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Submitted in partial fulfillment of the requirements for the Degree of\nBachelor of Engineering in Computer Engineering\n\nGujarat Technological University (GTU), Ahmedabad")
    r_sub.font.name = 'Arial'
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(0x19, 0x1C, 0x19)
    p_sub.paragraph_format.space_after = Pt(20)

    # Submitted By Box / Table
    tbl_team = doc.add_table(rows=1, cols=3)
    tbl_team.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_w = [2.2, 1.8, 2.4]
    headers_team = ["Student Name", "Enrollment No", "Designated Role"]
    data_team = [
        ["Patel Daksh", "260023107059", "Full Stack (Team Lead)"],
        ["Vala Maulik", "2600231522012", "Frontend / Backend"],
        ["Mori Dharmarajsinh K.", "260023146006", "Report Making & QA Testing"]
    ]
    format_table(tbl_team, col_w, headers_team, data_team, header_bg='1B5E20')

    # College Footer details
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(24)
    r_inst = p_inst.add_run("Department of Computer Engineering\nAHMEDABAD INSTITUTE OF TECHNOLOGY (AIT)\nNr. Vasantnagar Township, Gota-Ognaj Road, Ahmedabad, Gujarat - 380060\nWebsite: https://www.aitindia.in/\nAcademic Year: 2026-2027")
    r_inst.font.name = 'Arial'
    r_inst.font.size = Pt(10)
    r_inst.bold = True
    r_inst.font.color.rgb = RGBColor(0x19, 0x1C, 0x19)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CERTIFICATE OF APPROVAL
    # -------------------------------------------------------------
    p_cert_t = doc.add_paragraph()
    p_cert_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cert_t = p_cert_t.add_run("AHMEDABAD INSTITUTE OF TECHNOLOGY\nDEPARTMENT OF COMPUTER ENGINEERING")
    r_cert_t.bold = True
    r_cert_t.font.name = 'Arial'
    r_cert_t.font.size = Pt(13)
    r_cert_t.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    p_cert_sub = doc.add_paragraph()
    p_cert_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cert_sub = p_cert_sub.add_run("CERTIFICATE OF PROJECT COMPLETION")
    r_cert_sub.bold = True
    r_cert_sub.font.name = 'Arial'
    r_cert_sub.font.size = Pt(14)
    r_cert_sub.font.color.rgb = RGBColor(0x02, 0x77, 0xBD)
    p_cert_sub.paragraph_format.space_after = Pt(16)

    p_cert_body = doc.add_paragraph()
    p_cert_body.paragraph_format.line_spacing = 1.3
    p_cert_body.paragraph_format.space_after = Pt(14)
    r_cert = p_cert_body.add_run(
        "This is to certify that the Database Management System (DBMS) project entitled "
        "\"FreshCart — Grocery Buying App & Real-Time Cloud Inventory System\" has been successfully "
        "completed and submitted by the following students of Ahmedabad Institute of Technology (AIT), "
        "Ahmedabad, affiliated to Gujarat Technological University (GTU), towards partial fulfillment of the "
        "requirements for the Bachelor of Engineering (Computer Engineering) during the academic term 2026-2027:\n\n"
        "1. Patel Daksh — Enrollment No: 260023107059 (Full Stack Lead)\n"
        "2. Vala Maulik — Enrollment No: 2600231522012 (Frontend / Backend)\n"
        "3. Mori Dharmarajsinh Kishorsinh — Enrollment No: 260023146006 (Report Making & QA)\n\n"
        "The project demonstrates sound engineering principles in database schema design, real-time "
        "cloud synchronization, reactive modern mobile user interface architecture, accessibility compliance, "
        "and automated CI/CD deployment."
    )
    r_cert.font.name = 'Arial'
    r_cert.font.size = Pt(10.5)

    # Signature blocks
    tbl_sig = doc.add_table(rows=2, cols=3)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_sig.autofit = False
    sig_widths = [2.2, 2.2, 2.2]
    for r in tbl_sig.rows:
        for i, c in enumerate(r.cells):
            c.width = Inches(sig_widths[i])
            set_cell_border(c, top=dict(val='none'), bottom=dict(val='none'), left=dict(val='none'), right=dict(val='none'))

    # Row 0: empty spacing
    for c in tbl_sig.rows[0].cells:
        p = c.paragraphs[0]
        p.add_run("\n\n____________________\n")
    # Row 1: labels
    sig_labels = ["Internal Guide\nDept. of Computer Engg.\nAIT, Ahmedabad", 
                  "Head of Department (HOD)\nDept. of Computer Engg.\nAIT, Ahmedabad", 
                  "Principal\nAhmedabad Institute of Technology\n(AIT, Ahmedabad)"]
    for i, c in enumerate(tbl_sig.rows[1].cells):
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(sig_labels[i])
        r.font.name = 'Arial'
        r.font.size = Pt(9)
        r.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # DECLARATION & ACKNOWLEDGMENT
    # -------------------------------------------------------------
    p_dec_t = doc.add_paragraph()
    r = p_dec_t.add_run("DECLARATION OF ORIGINALITY")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    p_dec_t.paragraph_format.space_after = Pt(8)

    p_dec = doc.add_paragraph()
    p_dec.paragraph_format.line_spacing = 1.25
    r = p_dec.add_run(
        "We hereby declare that the project entitled \"FreshCart — Grocery Buying App & Real-Time Cloud Inventory System\" "
        "submitted to the Department of Computer Engineering, Ahmedabad Institute of Technology (AIT), Ahmedabad, "
        "is an authentic record of our own original work carried out under the guidance of our project faculty. "
        "The results and implementations embodied in this report have not been submitted to any other university or institute "
        "for the award of any degree or diploma.\n\n"
        "Date: November 30, 2026\n"
        "Place: AIT Campus, Ahmedabad, Gujarat\n\n"
        "Signatures:\n"
        "1. Patel Daksh (260023107059)  ____________________\n"
        "2. Vala Maulik (2600231522012)  ____________________\n"
        "3. Mori Dharmarajsinh Kishorsinh (260023146006)  ____________________"
    )
    r.font.name = 'Arial'
    r.font.size = Pt(10)
    p_dec.paragraph_format.space_after = Pt(18)

    p_ack_t = doc.add_paragraph()
    r = p_ack_t.add_run("ACKNOWLEDGMENT")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    p_ack_t.paragraph_format.space_after = Pt(8)

    p_ack = doc.add_paragraph()
    p_ack.paragraph_format.line_spacing = 1.25
    r = p_ack.add_run(
        "We express our sincere gratitude to Ahmedabad Institute of Technology (AIT), Ahmedabad (https://www.aitindia.in/) "
        "and Gujarat Technological University (GTU) for providing the resources, modern computational infrastructure, "
        "and intellectual ecosystem that enabled us to execute this comprehensive DBMS project.\n\n"
        "We are profoundly indebted to our Faculty Guide and the Head of the Department of Computer Engineering for their "
        "invaluable guidance, constructive critique, and continuous encouragement throughout all phases of development—from "
        "database schema normalization to reactive mobile state management and accessibility validation.\n\n"
        "Finally, we thank our peers and families for their unwavering encouragement during intensive testing and deployment."
    )
    r.font.name = 'Arial'
    r.font.size = Pt(10)

    doc.add_page_break()

    # -------------------------------------------------------------
    # ABSTRACT / EXECUTIVE SUMMARY
    # -------------------------------------------------------------
    p_abs_t = doc.add_paragraph()
    r = p_abs_t.add_run("ABSTRACT")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    p_abs_t.paragraph_format.space_after = Pt(10)

    p_abs = doc.add_paragraph()
    p_abs.paragraph_format.line_spacing = 1.3
    r = p_abs.add_run(
        "In the contemporary retail ecosystem, fast and dependable access to essential groceries requires seamless "
        "integration between customer-facing mobile interfaces and instantaneous inventory synchronization. "
        "FreshCart is a production-ready, cloud-synchronized grocery purchasing and inventory management application "
        "engineered for Android (API 24 to 34) utilizing Modern Android Development (MAD) practices.\n\n"
        "The project is structured around the Model-View-ViewModel (MVVM) Clean Architecture pattern. The user interface "
        "is built entirely declaratively with Jetpack Compose and Material 3, eliminating outdated imperative XML layouts. "
        "The data layer integrates a reactive cloud NoSQL database that delivers sub-second bidirectional synchronization across "
        "products, categories, customer orders, and administrative controls.\n\n"
        "Key highlights and academic engineering achievements include:\n"
        "• Dual Entry Model: Customer one-tap anonymous session entry paired with a secured Admin management dashboard.\n"
        "• Indian Currency Localization: Centralized PriceFormatter utilizing Indian number grouping (Lakhs and Crores: ₹1,25,000) "
        "and the Indian Rupee symbol (₹ / U+20B9) across all screens and billing invoices.\n"
        "• High-Contrast WCAG 2.1 AA Compliance: Rigorous accessibility refactoring achieving contrast ratios of 16.5:1 for body "
        "text and 7.5:1 for primary buttons, preventing dark-theme white-on-white text collision bugs.\n"
        "• Automated CI/CD Lifecycle: Fully automated Gradle build and APK packaging pipeline powered by GitHub Actions, culminating "
        "in versioned releases (v1.0.0, v1.0.1, and v1.0.2).\n"
        "• Comprehensive Multi-Contributor Synchronized Git Setup across team members (Patel Daksh, Vala Maulik, Mori Dharmarajsinh)."
    )
    r.font.name = 'Arial'
    r.font.size = Pt(10)

    doc.add_page_break()

    # -------------------------------------------------------------
    # TABLE OF CONTENTS
    # -------------------------------------------------------------
    p_toc_t = doc.add_paragraph()
    r = p_toc_t.add_run("TABLE OF CONTENTS")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(15)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    p_toc_t.paragraph_format.space_after = Pt(12)

    toc_items = [
        ("1. Introduction & Project Scope", "1"),
        ("    1.1 Background & Motivation", "1"),
        ("    1.2 Problem Definition", "2"),
        ("    1.3 Project Objectives", "2"),
        ("    1.4 Scope of the Application", "3"),
        ("    1.5 Team Composition & Roles Distribution Matrix", "3"),
        ("2. Requirement Analysis & Feasibility Study", "4"),
        ("    2.1 Functional Requirements", "4"),
        ("    2.2 Non-Functional Requirements", "5"),
        ("    2.3 Software & Hardware Specifications", "5"),
        ("    2.4 Feasibility Analysis (Technical, Operational, Economic)", "6"),
        ("3. System & Database Architecture", "7"),
        ("    3.1 Architectural Pattern (MVVM & Reactive State)", "7"),
        ("    3.2 Database Selection & Justification", "8"),
        ("    3.3 Entity-Relationship (ER) Modeling & Schema", "9"),
        ("    3.4 Data Dictionary & Collection Specifications", "10"),
        ("    3.5 Data Flow Modeling (Level 0 and Level 1 DFD)", "12"),
        ("4. Implementation Details & Technical Highlights", "13"),
        ("    4.1 Declarative UI Architecture (Jetpack Compose & Material 3)", "13"),
        ("    4.2 Real-Time Cloud Synchronization Engine", "14"),
        ("    4.3 Indian Rupee (₹) Currency & Number Grouping", "15"),
        ("    4.4 Accessibility & WCAG 2.1 AA Contrast Engineering", "16"),
        ("    4.5 Authentication & Admin Security Architecture", "17"),
        ("5. Testing & Quality Assurance", "18"),
        ("    5.1 Testing Methodology & Environment", "18"),
        ("    5.2 Test Matrix & Test Cases (Customer & Admin Workflows)", "19"),
        ("    5.3 Contrast & Accessibility Validation Results", "21"),
        ("6. CI/CD Automation & Team Git Synchronization", "22"),
        ("    6.1 GitHub Actions Workflow & Automated APK Generation", "22"),
        ("    6.2 Team Multi-Contributor Repository Synchronization", "23"),
        ("    6.3 Release Management (v1.0.0, v1.0.1, v1.0.2)", "24"),
        ("7. Results, Screen Walkthrough & Discussion", "25"),
        ("    7.1 Customer Journey Screen Walkthrough", "25"),
        ("    7.2 Admin Inventory & Order Dispatch Screen Walkthrough", "26"),
        ("8. Conclusion & Future Enhancements", "27"),
        ("    8.1 Concluding Remarks", "27"),
        ("    8.2 Proposed Future Enhancements", "27"),
        ("9. References & Institutional Web Links", "28")
    ]

    for title, page in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r_t = p.add_run(title)
        r_t.font.name = 'Arial'
        r_t.font.size = Pt(9.5)
        if not title.startswith("    "):
            r_t.bold = True
            r_t.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
        else:
            r_t.font.color.rgb = RGBColor(0x19, 0x1C, 0x19)
        # Leader dots
        dots_count = max(4, 75 - len(title))
        r_d = p.add_run(" " + "." * dots_count + " " + page)
        r_d.font.name = 'Arial'
        r_d.font.size = Pt(9)
        r_d.font.color.rgb = RGBColor(0x72, 0x79, 0x71)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION & PROJECT SCOPE
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 1: INTRODUCTION & PROJECT SCOPE")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("1.1 Background & Motivation", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "Grocery shopping represents one of the highest frequency retail transactions worldwide. "
        "With the proliferation of smartphone adoption and high-speed cellular networks in India, "
        "consumers increasingly expect instant digital access to fresh produce, pantry staples, and "
        "household goods. However, developing mobile grocery solutions requires overcoming significant "
        "database and engineering hurdles: high data volatility, dynamic stock deprecation, concurrent "
        "order placement, and the necessity for instant real-time synchronization between what the customer "
        "sees and what the warehouse possesses.\n\n"
        "FreshCart was conceptualized and developed at Ahmedabad Institute of Technology (AIT) to demonstrate "
        "how modern reactive software paradigms, combined with cloud database synchronization, can eliminate "
        "catalog discrepancies, reduce cart abandonment, and offer an intuitive experience tailored specifically "
        "to the Indian demographic."
    )

    doc.add_heading("1.2 Problem Definition", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "Traditional e-commerce mobile applications frequently suffer from three critical architectural flaws:\n"
        "1. Stale Data Caching: Users add items to their cart only to discover during checkout that the item is out of stock.\n"
        "2. Friction-Heavy Customer Onboarding: Mandatory lengthy registration forms cause significant drop-offs.\n"
        "3. Inappropriate Localization & Visual Defects: Displaying foreign currencies ($ USD) or failing WCAG contrast standards "
        "when devices switch to dark mode, rendering text unreadable."
    )

    doc.add_heading("1.3 Project Objectives", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "The overarching objectives of the FreshCart DBMS project include:\n"
        "• Architecting a real-time reactive database schema ensuring instant synchronization between store managers and shoppers.\n"
        "• Providing seamless dual-login capability: one-tap frictionless customer entry and password-protected admin store control.\n"
        "• Designing a strictly localized currency subsystem using Indian numbering (₹ / INR, Lakhs and Crores).\n"
        "• Guaranteeing 100% WCAG 2.1 AA accessibility compliance across all components.\n"
        "• Enforcing professional enterprise DevOps via automated GitHub Actions CI/CD."
    )

    doc.add_heading("1.4 Team Composition & Roles Distribution Matrix", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "The project was executed by a collaborative team of three engineering students at Ahmedabad Institute of Technology. "
        "The roles, responsibilities, and key deliverables were structured as follows:"
    )

    tbl_roles = doc.add_table(rows=1, cols=4)
    format_table(tbl_roles, [1.6, 1.4, 1.5, 2.0],
                 ["Member Name", "Enrollment No", "Assigned Role", "Key Technical Deliverables"],
                 [
                     ["Patel Daksh\n(Team Lead)", "260023107059", "Full Stack", 
                      "System architecture, Jetpack Compose UI, MVVM ViewModels, Cloud Realtime Database integration, CI/CD pipeline automation."],
                     ["Vala Maulik", "2600231522012", "Frontend / Backend", 
                      "Component design, Material 3 theming, database schema structuring, real-time listeners, state collection & cart calculations."],
                     ["Mori Dharmarajsinh K.", "260023146006", "Report Making & QA", 
                      "Comprehensive academic documentation, test case formulation, accessibility/contrast auditing, end-to-end user acceptance testing."]
                 ],
                 header_bg='1B5E20')

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 2: REQUIREMENT ANALYSIS & FEASIBILITY STUDY
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 2: REQUIREMENT ANALYSIS & FEASIBILITY STUDY")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("2.1 Functional Requirements", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "• FR-01 (Dual Entry): The launch screen must offer 'Continue as Customer' (immediate anonymous session creation) "
        "and 'Admin Login' (credential-verified entry).\n"
        "• FR-02 (Catalog Browsing & Search): Real-time searchable and category-filtered product listings with live pricing and stock status.\n"
        "• FR-03 (Shopping Cart & Order Placement): Dynamic subtotal and grand total computation with instant order persistence to the cloud.\n"
        "• FR-04 (Admin Inventory CRUD): Full administrative capability to add new products, edit descriptions, change categories, "
        "and adjust prices and stock quantities with immediate client-side reflection.\n"
        "• FR-05 (Admin Order Dispatch): Real-time tracking of incoming orders categorized by state (Pending, Packed, Out for Delivery, Delivered, Cancelled)."
    )

    doc.add_heading("2.2 Non-Functional Requirements", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "• NFR-01 (Real-Time Latency): Cloud database updates must propagate to all connected clients within 800 milliseconds.\n"
        "• NFR-02 (Brand Integrity): The app must NEVER reveal underlying library, technology, or database names in the UI.\n"
        "• NFR-03 (Accessibility Compliance): All text and interactive surfaces must meet or exceed WCAG 2.1 AA contrast thresholds (≥ 4.5:1 for normal text, ≥ 3.0:1 for large text).\n"
        "• NFR-04 (Localization): All monetary values must strictly render with the Indian Rupee symbol (₹) and Indian number grouping (e.g., ₹1,499 and ₹1,25,000)."
    )

    doc.add_heading("2.3 Software & Hardware Specifications", level=2)
    tbl_specs = doc.add_table(rows=1, cols=3)
    format_table(tbl_specs, [2.0, 2.2, 2.3],
                 ["Layer", "Specification Requirement", "Environment / Version"],
                 [
                     ["Mobile Client OS", "Android OS", "Min SDK 24 (Nougat) to Target SDK 34 (Android 14)"],
                     ["Programming Language", "Kotlin", "Version 1.9.22 / Coroutines 1.7.3"],
                     ["UI Framework", "Jetpack Compose", "BOM 2024.02.00 / Material 3"],
                     ["Database Engine", "Cloud NoSQL Realtime DB", "Sub-second bidirectional WebSockets"],
                     ["Build Automation", "Gradle & GitHub Actions", "Gradle 8.4, OpenJDK 17 (Temurin), Ubuntu Runner"],
                     ["Documentation Tools", "Academic Suite", "Python docx, LibreOffice Headless, Matplotlib"]
                 ],
                 header_bg='0277BD')

    doc.add_heading("2.4 Feasibility Study", level=2)
    add_callout(doc, "Technical Feasibility", 
                "The utilization of Jetpack Compose combined with Kotlin StateFlow and Cloud Realtime Database eliminates the need for expensive physical backend infrastructure while providing enterprise-grade reliability.")
    add_callout(doc, "Operational & Economic Feasibility", 
                "The cloud serverless architecture eliminates upfront capital expenditures, while the zero-friction customer onboarding ensures minimal user resistance and high operational adoption.", bg_hex='FFF3E0', border_hex='E65100')

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 3: SYSTEM & DATABASE ARCHITECTURE
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 3: SYSTEM & DATABASE ARCHITECTURE")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("3.1 Architectural Pattern (MVVM Clean Architecture)", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "FreshCart strictly adheres to the Model-View-ViewModel (MVVM) Clean Architecture pattern endorsed by Google "
        "for Modern Android Development. The application decouples UI rendering from business logic and database persistence:\n"
        "1. View (Compose UI): Stateless composable functions that observe immutable state flows and dispatch user actions.\n"
        "2. ViewModel: Exposes observable StateFlow streams and coordinates data transformations and business rules.\n"
        "3. Model & Data Repository: Manages data classes, Indian Rupee formatting, and cloud synchronization listeners."
    )

    if os.path.exists('docs/report_assets/architecture_diagram.png'):
        doc.add_picture('docs/report_assets/architecture_diagram.png', width=Inches(6.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 3.1: FreshCart Multitier MVVM & Real-Time Sync Architecture")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_heading("3.2 Database Selection & Justification", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "In traditional grocery applications, relational databases (SQL) require repeated polling (e.g. GET /api/products) "
        "to check for updated stock or order status, introducing network overhead and stale state. "
        "FreshCart uses a Cloud Realtime NoSQL JSON-tree database. The key academic justifications are:\n"
        "• Event-Driven Push: State changes are broadcast over persistent WebSocket connections to all active clients within milliseconds.\n"
        "• Built-in Offline Persistence: The database maintains local memory cache, allowing uninterrupted browsing during intermittent mobile network connectivity.\n"
        "• Flexible Schema: Catalog attributes and order structures can evolve seamlessly without demanding schema migrations."
    )

    doc.add_heading("3.3 Entity-Relationship (ER) Modeling & Schema", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "The conceptual schema comprises five primary entity sets: Category, Product, Order, OrderItem, and AdminConfig. "
        "The relationships adhere to strict integrity constraints: each Product belongs to exactly one Category (1:N), "
        "each Order contains multiple OrderItems (1:N), and each OrderItem references an underlying Product catalog entry."
    )

    if os.path.exists('docs/report_assets/er_diagram.png'):
        doc.add_picture('docs/report_assets/er_diagram.png', width=Inches(6.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 3.2: FreshCart Entity-Relationship (ER) Schema")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_heading("3.4 Data Dictionary & Collection Specifications", level=2)
    
    # Table 1: Products
    doc.add_paragraph("Table 3.1: Data Dictionary — 'products' Node").runs[0].bold = True
    tbl_p = doc.add_table(rows=1, cols=4)
    format_table(tbl_p, [1.5, 1.2, 1.0, 2.8],
                 ["Field Name", "Data Type", "Key", "Description & Constraints"],
                 [
                     ["id", "String", "PK", "Unique product identifier (e.g., 'prod_001')"],
                     ["name", "String", "-", "Display name of grocery item (e.g., 'Alphonso Mango')"],
                     ["description", "String", "-", "Nutritional and packaging description"],
                     ["category", "String", "FK", "Category reference name (e.g., 'Fruits')"],
                     ["price", "Double", "-", "Price in Indian Rupees (₹), non-negative"],
                     ["stock", "Int", "-", "Available inventory unit count (>= 0)"],
                     ["imageUrl", "String", "-", "Direct HTTPS link to high-res product image"],
                     ["isLowStock", "Boolean", "-", "Computed flag: stock > 0 && stock <= 5"],
                     ["isOutOfStock", "Boolean", "-", "Computed flag: stock == 0"]
                 ],
                 header_bg='1B5E20')

    # Table 2: Orders
    doc.add_paragraph("\nTable 3.2: Data Dictionary — 'orders' Node").runs[0].bold = True
    tbl_o = doc.add_table(rows=1, cols=4)
    format_table(tbl_o, [1.5, 1.2, 1.0, 2.8],
                 ["Field Name", "Data Type", "Key", "Description & Constraints"],
                 [
                     ["id", "String", "PK", "Unique order identifier (e.g., 'ORD-1732958210')"],
                     ["customerId", "String", "FK", "Unique anonymous session ID of buyer"],
                     ["customerPhone", "String", "-", "10-digit Indian contact phone number"],
                     ["deliveryAddress", "String", "-", "Complete delivery location & postal code"],
                     ["total", "Double", "-", "Grand total order value in ₹"],
                     ["status", "String", "-", "Workflow state: Pending, Packed, Out for Delivery, Delivered, Cancelled"],
                     ["createdAt", "Long", "-", "Unix epoch timestamp in milliseconds"]
                 ],
                 header_bg='0277BD')

    doc.add_heading("3.5 Data Flow Modeling (Level 1 DFD)", level=2)
    if os.path.exists('docs/report_assets/dfd_diagram.png'):
        doc.add_picture('docs/report_assets/dfd_diagram.png', width=Inches(6.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 3.3: FreshCart Level 1 Data Flow Diagram (DFD)")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 4: IMPLEMENTATION DETAILS & TECHNICAL HIGHLIGHTS
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 4: IMPLEMENTATION DETAILS & TECHNICAL HIGHLIGHTS")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("4.1 Declarative UI Architecture (Jetpack Compose)", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "FreshCart completely abandons legacy imperative Android Views in favor of Jetpack Compose. "
        "The entire customer and admin interface is structured as a composition of reactive composable functions. "
        "State hoisting is utilized to pass immutable data down and hoist events up to the ViewModel. "
        "Coil (Coroutine Image Loader) handles asynchronous caching and rendering of grocery visuals with smooth crossfade effects."
    )

    doc.add_heading("4.2 Indian Rupee (₹) Currency & Number Grouping", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "A critical engineering requirement was localizing the currency to Indian standards. "
        "Western currency formatters group digits in thousands (e.g. 1,000,000 for one million). "
        "In India, amounts follow the Lakh and Crore grouping (e.g. 10,00,000 for ten lakhs). "
        "Furthermore, integer prices must omit superfluous decimal places (₹100 instead of ₹100.00), "
        "while fractional paise amounts must be preserved (₹99.50).\n\n"
        "FreshCart centralized this formatting logic inside a standalone singleton:"
    )

    add_callout(doc, "PriceFormatter Implementation (Kotlin)",
                "PriceFormatter.format(price: Double): String\n"
                "• Splits integer and decimal portions\n"
                "• Applies first grouping at 3 digits from right, followed by 2-digit groups to the left\n"
                "• Prefixes the official Unicode Rupee symbol (₹ / U+20B9)\n"
                "• Verified outputs: ₹10, ₹999, ₹1,499, ₹12,999, ₹1,25,000, ₹10,00,000",
                bg_hex='F4FBF4', border_hex='1B5E20')

    doc.add_heading("4.3 Accessibility & WCAG 2.1 AA Contrast Refactoring", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "During testing on devices with System Dark Theme enabled, standard Material 3 defaulted text composables "
        "to near-white (#E6E1E5) while cards retained hardcoded white backgrounds (#FFFFFF), rendering content invisible. "
        "To resolve this, the team performed a comprehensive UI refactoring:\n"
        "1. Theme Enforcement: Locked light color scheme in Theme.kt to safeguard grocery brand clarity.\n"
        "2. Semantic Color Tokens: Replaced all hardcoded colors with theme tokens in Color.kt.\n"
        "3. WCAG AA & AAA Compliance: Contrast ratios were measured using the standard relative luminance formula:\n"
        "   Contrast Ratio = (L1 + 0.05) / (L2 + 0.05)"
    )

    if os.path.exists('docs/report_assets/contrast_chart.png'):
        doc.add_picture('docs/report_assets/contrast_chart.png', width=Inches(6.2))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 4.1: FreshCart WCAG 2.1 Contrast Ratios vs Accessibility Standards")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 5: TESTING & QUALITY ASSURANCE
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 5: TESTING & QUALITY ASSURANCE")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("5.1 Testing Methodology", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "Under the leadership of Mori Dharmarajsinh K. (Report & QA Lead), rigorous verification was conducted "
        "across unit, integration, and user-acceptance test phases. Testing encompassed Android physical devices "
        "(OnePlus, Samsung Galaxy, Xiaomi) as well as automated CI build runners."
    )

    doc.add_heading("5.2 Test Cases Matrix", level=2)
    tbl_tests = doc.add_table(rows=1, cols=5)
    format_table(tbl_tests, [0.8, 1.8, 1.8, 1.4, 0.7],
                 ["TC ID", "Test Scenario", "Expected Outcome", "Actual Result", "Status"],
                 [
                     ["TC-01", "Customer One-Tap Entry", "Immediate anonymous login without form", "Navigated to catalog in <300ms", "PASS"],
                     ["TC-02", "Admin Password Entry", "Validates password; rejects wrong pass", "Correctly rejected wrong password", "PASS"],
                     ["TC-03", "Catalog Real-Time Sync", "Changes in admin reflect in customer UI", "Instant live update without refresh", "PASS"],
                     ["TC-04", "Rupee Symbol Display", "Shows '₹', never '$' or 'USD'", "₹ displayed across all screens", "PASS"],
                     ["TC-05", "Indian Number Grouping", "Formats 1499 as ₹1,499 & 125000 as ₹1,25,000", "Lakh/Crore grouping verified", "PASS"],
                     ["TC-06", "Whole Rupee Decimals", "₹100 displayed without '.00'", "Clean integer format verified", "PASS"],
                     ["TC-07", "Cart Quantity Stepper", "Increment/decrement updates subtotal", "Real-time reactive calculation", "PASS"],
                     ["TC-08", "Out-of-Stock Restriction", "Disables Add button when stock=0", "Button disabled & badge shown", "PASS"],
                     ["TC-09", "Dark Theme Contrast", "Text remains dark on light cards", "16.5:1 contrast verified", "PASS"],
                     ["TC-10", "Admin Quick Price Edit", "Tapping price allows inline update", "Updated in cloud database instantly", "PASS"],
                     ["TC-11", "Order Pipeline Dispatch", "Admin changes status to 'Delivered'", "Status badge updates in customer tab", "PASS"],
                     ["TC-12", "GitHub Actions CI Build", "Gradle assembleDebug produces APK", "Green build, APK generated", "PASS"]
                 ],
                 header_bg='1B5E20')

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 6: CI/CD AUTOMATION & TEAM GIT SYNCHRONIZATION
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 6: CI/CD AUTOMATION & TEAM GIT SYNCHRONIZATION")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("6.1 GitHub Actions Workflow & Automated APK Generation", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "A cornerstone of the FreshCart engineering standard is zero reliance on manual local builds. "
        "A continuous integration and continuous deployment (CI/CD) workflow was configured in `.github/workflows/build-apk.yml`. "
        "Whenever code is pushed or a Pull Request is opened against the `main` branch, the runner:\n"
        "1. Provisions an Ubuntu virtual environment with JDK 17 (Temurin).\n"
        "2. Grants executable permissions to the Gradle wrapper (`./gradlew`).\n"
        "3. Executes `assembleDebug` with build caching.\n"
        "4. Generates and uploads the release artifact `FreshCart-v1.0.apk`.\n"
        "5. Automatically publishes an official versioned GitHub Release."
    )

    doc.add_heading("6.2 Team Multi-Contributor Repository Synchronization", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "To ensure all three team members have synchronized access to the codebase, the repository at "
        "`https://github.com/Daksh159357/FreshCart` was configured with multi-contributor access. "
        "Invitations were extended and accepted via the GitHub REST API, and synchronized personal repository "
        "forks were established for all members:"
    )

    tbl_git = doc.add_table(rows=1, cols=4)
    format_table(tbl_git, [1.6, 1.4, 1.8, 1.7],
                 ["Member Name", "Enrollment No", "GitHub Account", "Access & Repository Link"],
                 [
                     ["Patel Daksh (Lead)", "260023107059", "Daksh159357", "Owner: github.com/Daksh159357/FreshCart"],
                     ["Vala Maulik", "2600231522012", "valawmeet-ctrl", "Collaborator / Fork: github.com/valawmeet-ctrl/FreshCart"],
                     ["Mori Dharmarajsinh K.", "260023146006", "moridharmaraj19-del", "Collaborator / Fork: github.com/moridharmaraj19-del/FreshCart"]
                 ],
                 header_bg='0277BD')

    doc.add_heading("6.3 Release Versioning Milestones", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "• v1.0.0: Initial production-ready release with Dual-Login and live catalog.\n"
        "• v1.0.1: Indian Rupee (₹) currency overhaul with PriceFormatter Indian numbering.\n"
        "• v1.0.2: Full WCAG 2.1 AA text contrast and theme refactoring, ensuring zero white-on-white text defects."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 7: RESULTS & SCREEN WALKTHROUGH
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 7: RESULTS, SCREEN WALKTHROUGH & DISCUSSION")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("7.1 Customer Journey Screen Walkthrough", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "The customer user journey begins on the frictionless welcome screen. Upon tapping 'Continue as Customer', "
        "an anonymous authenticated session is provisioned transparently. The shopper enters the grocery catalog "
        "featuring high-resolution visuals, category filters, and clear Indian Rupee pricing (₹). "
        "Adding items updates the floating shopping badge and live cart sheet. During checkout, users provide their "
        "delivery details, after which an order record is persisted to the cloud."
    )

    if os.path.exists('docs/report_assets/screen_customer_flow.png'):
        doc.add_picture('docs/report_assets/screen_customer_flow.png', width=Inches(6.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 7.1: FreshCart Customer Experience — Live Grocery Catalog and Cart")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_heading("7.2 Admin Inventory & Order Dispatch Screen Walkthrough", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "Upon authenticating with the store manager password, the Admin Console opens. Store operators are immediately "
        "presented with an amber 'Restock Needed' banner if any inventory items fall below critical thresholds (<= 5 units). "
        "Admins can adjust stock with one-tap steppers, edit prices inline, and manage category listings. "
        "The Order Dispatch tab enables updating order statuses (Pending -> Packed -> Out for Delivery -> Delivered)."
    )

    if os.path.exists('docs/report_assets/screen_admin_flow.png'):
        doc.add_picture('docs/report_assets/screen_admin_flow.png', width=Inches(6.4))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p_cap.add_run("Figure 7.2: FreshCart Admin Experience — Restock Alerts & Order Pipeline")
        r.italic = True
        r.font.size = Pt(8.5)
        p_cap.paragraph_format.space_after = Pt(14)

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 8: CONCLUSION & FUTURE ENHANCEMENTS
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    r = p.add_run("CHAPTER 8: CONCLUSION & FUTURE ENHANCEMENTS")
    r.bold = True
    r.font.name = 'Arial'
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)

    doc.add_heading("8.1 Concluding Remarks", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "The FreshCart project exemplifies a modern, production-ready solution to real-time grocery retail. "
        "By synthesizing Jetpack Compose, Kotlin Coroutines, reactive cloud NoSQL synchronization, and localized Indian "
        "currency engineering, the application provides an effortless shopping experience paired with comprehensive "
        "store oversight. Through collaborative teamwork at Ahmedabad Institute of Technology (AIT), all functional, "
        "architectural, and accessibility benchmarks were fulfilled with excellence."
    )

    doc.add_heading("8.2 Proposed Future Enhancements", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "While the system currently fulfills all production and academic goals, several extensions are planned:\n"
        "1. Integrated UPI Payment Gateway: Incorporating Razorpay/PhonePe SDKs for automated digital payments.\n"
        "2. Geolocation & Live Delivery Tracking: Visual delivery boy routing via Google Maps API.\n"
        "3. Machine Learning Recommendations: Personalized grocery bundles based on historical purchase patterns.\n"
        "4. Push Notifications: Instant order dispatch alerts using Cloud Messaging (FCM)."
    )

    doc.add_heading("9. References & Institutional Web Links", level=2)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.25
    p.add_run(
        "1. Ahmedabad Institute of Technology (AIT) Official Portal: https://www.aitindia.in/\n"
        "2. Gujarat Technological University (GTU) Academic Regulations: https://www.gtu.ac.in/\n"
        "3. FreshCart Official GitHub Repository: https://github.com/Daksh159357/FreshCart\n"
        "4. Collaborator Profile (Vala Maulik): https://github.com/valawmeet-ctrl/FreshCart\n"
        "5. Collaborator Profile (Mori Dharmarajsinh): https://github.com/moridharmaraj19-del/FreshCart\n"
        "6. Android Jetpack Compose Documentation, Google Developers: https://developer.android.com/compose\n"
        "7. Web Content Accessibility Guidelines (WCAG) 2.1: https://www.w3.org/TR/WCAG21/"
    )

    output_path = 'docs/report/FreshCart_DBMS_Project_Report_AIT.docx'
    doc.save(output_path)
    print(f"Successfully generated: {output_path}")

if __name__ == '__main__':
    build_report()
