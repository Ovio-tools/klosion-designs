#!/usr/bin/env python3
"""Generate sample PDF documents for the document site."""

import struct
import zlib
import os

def make_pdf(title, sections):
    """Build a minimal but valid PDF with text content."""

    def encode_text(text):
        # Escape special PDF string characters
        return text.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')

    # Build page content stream
    lines = []
    y = 750
    lines.append("BT")
    lines.append("/F1 20 Tf")
    lines.append(f"50 {y} Td")
    lines.append(f"({encode_text(title)}) Tj")
    y -= 35

    lines.append("/F1 10 Tf")
    lines.append(f"0 -{35} Td")  # move down from title
    y -= 10

    for section_title, paragraphs in sections:
        y -= 20
        lines.append("/F2 13 Tf")
        lines.append(f"0 -30 Td")
        lines.append(f"({encode_text(section_title)}) Tj")
        lines.append("/F1 10 Tf")
        for para in paragraphs:
            # Word-wrap at ~85 chars
            words = para.split()
            current_line = ""
            for word in words:
                test = (current_line + " " + word).strip()
                if len(test) > 85:
                    lines.append(f"0 -15 Td")
                    lines.append(f"({encode_text(current_line)}) Tj")
                    current_line = word
                else:
                    current_line = test
            if current_line:
                lines.append(f"0 -15 Td")
                lines.append(f"({encode_text(current_line)}) Tj")
            lines.append(f"0 -8 Td")  # paragraph spacing

    lines.append("ET")
    content = "\n".join(lines).encode("latin-1")

    # Object 1: Catalog
    obj1 = b"<< /Type /Catalog /Pages 2 0 R >>"
    # Object 2: Pages
    obj2 = b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"
    # Object 3: Page
    obj3 = (
        b"<< /Type /Page /Parent 2 0 R "
        b"/MediaBox [0 0 612 792] "
        b"/Contents 4 0 R "
        b"/Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> "
        b">>"
    )
    # Object 4: Content stream
    obj4 = b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"\nendstream"
    # Object 5: Helvetica font
    obj5 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
    # Object 6: Helvetica-Bold font
    obj6 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"

    objects = [obj1, obj2, obj3, obj4, obj5, obj6]

    # Build PDF body
    pdf = b"%PDF-1.4\n"
    offsets = []
    for i, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf += f"{i} 0 obj\n".encode()
        pdf += obj
        pdf += b"\nendobj\n"

    # Cross-reference table
    xref_offset = len(pdf)
    pdf += b"xref\n"
    pdf += f"0 {len(objects) + 1}\n".encode()
    pdf += b"0000000000 65535 f \n"
    for offset in offsets:
        pdf += f"{offset:010d} 00000 n \n".encode()

    pdf += b"trailer\n"
    pdf += f"<< /Size {len(objects) + 1} /Root 1 0 R >>\n".encode()
    pdf += b"startxref\n"
    pdf += f"{xref_offset}\n".encode()
    pdf += b"%%EOF\n"

    return pdf


# --- Document definitions ---

documents = [
    {
        "path": "contracts/standard-service-agreement.pdf",
        "title": "Standard Service Agreement",
        "sections": [
            ("1. Parties", [
                "This Standard Service Agreement (\"Agreement\") is entered into as of the date signed below, between the Service Provider and the Client named herein."
            ]),
            ("2. Scope of Work", [
                "The Service Provider agrees to perform the services described in the attached Statement of Work (SOW), which is incorporated herein by reference.",
                "Any changes to the scope must be agreed upon in writing by both parties prior to commencement of additional work."
            ]),
            ("3. Payment Terms", [
                "The Client agrees to pay the Service Provider the fees set forth in the SOW within thirty (30) days of receipt of invoice.",
                "Late payments shall accrue interest at a rate of 1.5% per month on the outstanding balance."
            ]),
            ("4. Term and Termination", [
                "This Agreement shall commence on the Effective Date and continue until the services are completed, unless earlier terminated.",
                "Either party may terminate this Agreement upon thirty (30) days written notice."
            ]),
            ("5. Limitation of Liability", [
                "In no event shall either party be liable for indirect, incidental, or consequential damages arising out of this Agreement."
            ]),
            ("6. Governing Law", [
                "This Agreement shall be governed by and construed in accordance with the laws of the applicable jurisdiction."
            ]),
        ]
    },
    {
        "path": "contracts/nda-template.pdf",
        "title": "Non-Disclosure Agreement (NDA)",
        "sections": [
            ("1. Purpose", [
                "This Mutual Non-Disclosure Agreement (\"NDA\") is entered into to protect confidential and proprietary information exchanged between the parties for the purpose of evaluating a potential business relationship."
            ]),
            ("2. Definition of Confidential Information", [
                "\"Confidential Information\" means any data or information, oral or written, that is designated as confidential or that reasonably should be understood to be confidential.",
                "This includes, but is not limited to, business plans, trade secrets, financial data, customer lists, and technical specifications."
            ]),
            ("3. Obligations of Receiving Party", [
                "The Receiving Party agrees to: (a) hold Confidential Information in strict confidence; (b) not disclose it to third parties without prior written consent; (c) use it solely for the purpose stated herein."
            ]),
            ("4. Exclusions", [
                "Obligations do not apply to information that: (a) is or becomes publicly known through no breach of this Agreement; (b) was rightfully known before receipt; (c) is independently developed without use of Confidential Information."
            ]),
            ("5. Term", [
                "This Agreement shall remain in effect for two (2) years from the Effective Date, unless extended in writing by both parties."
            ]),
            ("6. Remedies", [
                "Both parties acknowledge that breach of this Agreement may cause irreparable harm and that monetary damages may be insufficient. Injunctive relief may be sought without bond."
            ]),
        ]
    },
    {
        "path": "contracts/independent-contractor-agreement.pdf",
        "title": "Independent Contractor Agreement",
        "sections": [
            ("1. Relationship of the Parties", [
                "The parties agree that the Contractor is an independent contractor and not an employee, agent, or partner of the Company.",
                "The Contractor is responsible for all applicable taxes, insurance, and benefits."
            ]),
            ("2. Services", [
                "The Contractor agrees to provide services as described in Schedule A attached hereto.",
                "Contractor retains the right to perform services for other clients, provided there is no conflict of interest."
            ]),
            ("3. Compensation", [
                "The Company shall pay the Contractor the rate specified in Schedule A upon submission of an invoice.",
                "Payment will be made within fifteen (15) business days of invoice receipt."
            ]),
            ("4. Intellectual Property", [
                "All work product, inventions, and deliverables created by the Contractor in performance of the Services shall be the sole property of the Company (work-for-hire).",
                "Contractor assigns all rights, title, and interest in such work product to the Company."
            ]),
            ("5. Confidentiality", [
                "Contractor agrees to keep all Company information confidential during and after the term of this Agreement."
            ]),
            ("6. Termination", [
                "Either party may terminate this Agreement with fourteen (14) days written notice. Company may terminate immediately for cause."
            ]),
        ]
    },
    {
        "path": "guides/employee-handbook.pdf",
        "title": "Employee Handbook",
        "sections": [
            ("Welcome", [
                "Welcome to the team! This handbook is your guide to our company culture, policies, and the resources available to you as an employee.",
                "Please read it carefully and keep it as a reference throughout your employment."
            ]),
            ("Code of Conduct", [
                "We expect all employees to act with integrity, respect, and professionalism at all times.",
                "Harassment, discrimination, and dishonest conduct are strictly prohibited and may result in immediate termination."
            ]),
            ("Work Hours and Remote Work", [
                "Standard work hours are 9:00 AM to 5:00 PM, Monday through Friday. Flexible arrangements may be approved by your manager.",
                "Remote work is available for eligible roles. Please refer to the Remote Work Policy document for details."
            ]),
            ("Benefits", [
                "Full-time employees are eligible for health, dental, and vision insurance beginning on their first day.",
                "We offer a 401(k) plan with a 4% company match, 15 days PTO per year, and 10 paid public holidays."
            ]),
            ("Performance Reviews", [
                "Performance reviews are conducted annually in December. Mid-year check-ins are encouraged.",
                "Reviews assess goal completion, core competencies, and growth areas."
            ]),
            ("Disciplinary Process", [
                "Issues are typically addressed with a verbal warning, followed by a written warning, and then termination if unresolved.",
                "Serious violations may result in immediate termination without prior warning."
            ]),
        ]
    },
    {
        "path": "guides/onboarding-guide.pdf",
        "title": "Onboarding Guide",
        "sections": [
            ("Welcome to Your First Day", [
                "Congratulations on joining the team! This guide will walk you through your first 30, 60, and 90 days.",
                "Your manager and People Operations team are here to support you every step of the way."
            ]),
            ("First 30 Days: Orientation", [
                "Complete all compliance training modules in the HR portal.",
                "Meet with your manager to review your role, goals, and expectations.",
                "Set up your workstation, accounts, and access credentials with IT support.",
                "Attend the new employee orientation session held every second Monday."
            ]),
            ("Days 31-60: Integration", [
                "Begin contributing to your team's current projects under guidance.",
                "Schedule 1:1 meetings with key stakeholders in your department.",
                "Complete your 30-day check-in with HR to share early feedback."
            ]),
            ("Days 61-90: Contribution", [
                "Own your first independent deliverable with manager sign-off.",
                "Share a 90-day reflection document outlining achievements and goals.",
                "Participate in a department all-hands or team retrospective."
            ]),
            ("Key Contacts", [
                "IT Helpdesk: it-help@company.com",
                "People Operations: hr@company.com",
                "Your direct manager: listed in your offer letter."
            ]),
        ]
    },
    {
        "path": "forms/client-intake-form.pdf",
        "title": "Client Intake Form",
        "sections": [
            ("Instructions", [
                "Please complete all sections of this form prior to your first meeting with our team.",
                "This information helps us understand your needs and prepare the most relevant resources for your engagement."
            ]),
            ("Section 1: Contact Information", [
                "Full Name: ___________________________________",
                "Company Name: ________________________________",
                "Email Address: ________________________________",
                "Phone Number: ________________________________",
                "Preferred Contact Method: [ ] Email  [ ] Phone  [ ] Video Call",
            ]),
            ("Section 2: Project Overview", [
                "Briefly describe your project or engagement goals:",
                "_______________________________________________",
                "_______________________________________________",
                "Estimated project start date: ___________________",
                "Estimated budget range: ________________________",
            ]),
            ("Section 3: Current Challenges", [
                "What challenges are you currently facing that this engagement should address?",
                "_______________________________________________",
                "_______________________________________________",
            ]),
            ("Section 4: Success Criteria", [
                "How will you measure the success of this engagement?",
                "_______________________________________________",
                "Have you worked with a similar service provider before? [ ] Yes  [ ] No",
            ]),
            ("Consent", [
                "By submitting this form, you consent to the collection and use of the information provided for the purpose of delivering our services.",
                "Signature: ____________________  Date: __________",
            ]),
        ]
    },
]

base_dir = os.path.join(os.path.dirname(__file__), "..", "public", "pdfs")

for doc in documents:
    pdf_bytes = make_pdf(doc["title"], doc["sections"])
    out_path = os.path.join(base_dir, doc["path"])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(pdf_bytes)
    print(f"Created: {doc['path']}")

print("Done.")
