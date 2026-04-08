#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Complete SRS Document Generator for Golden 68 Framework
Generates a comprehensive Software Requirements Specification document
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_page_break(doc):
    """Add a page break"""
    doc.add_page_break()

def add_heading_with_spacing(doc, text, level=1, page_break=False):
    """Add a heading with custom spacing"""
    if page_break:
        add_page_break(doc)
    heading = doc.add_heading(text, level=level)
    return heading

def add_para(doc, text, bold=False, spacing_after=200):
    """Add a paragraph with custom formatting"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    if bold:
        run.font.bold = True
    # Set spacing
    p_fmt = p.paragraph_format
    p_fmt.space_after = Pt(spacing_after / 100)
    return p

def create_table(doc, headers, rows, widths=None):
    """Create a formatted table"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    
    # Header row
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        # Make header bold and centered
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.font.bold = True
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Add gray shading
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), 'D3D3D3')
        hdr_cells[i]._element.get_or_add_tcPr().append(shading_elm)
    
    # Data rows
    for i, row_data in enumerate(rows):
        row_cells = table.rows[i + 1].cells
        for j, cell_text in enumerate(row_data):
            row_cells[j].text = cell_text
    
    return table

# Create document
print("Creating SRS document...")
doc = Document()

# Set default styles
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# ============================================================================
# COVER PAGE
# ============================================================================
print("Adding cover page...")

title = doc.add_paragraph('Software Requirements Specification (SRS)')
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.runs[0].font.size = Pt(20)
title.runs[0].font.bold = True

subtitle = doc.add_paragraph('Golden 68 - AI Compliance & Audit Framework')
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.runs[0].font.size = Pt(18)
subtitle.runs[0].font.bold = True

version = doc.add_paragraph('Version 1.0')
version.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()  # Spacing

prepared = doc.add_paragraph('Prepared by')
prepared.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Team table
create_table(doc, 
    ['Name', 'Roll No.', 'Email-ID', 'Signature'],
    [
        ['Matrix Agent', 'MA001', 'matrix.agent@golden68.ai', ''],
        ['', '', '', '']
    ]
)

doc.add_paragraph()  # Spacing

# Course details
create_table(doc,
    ['Course Name', 'Advanced AI Systems & Compliance'],
    [['Project Guide', 'Dr. AI Safety Expert']]
)

doc.add_paragraph()  # Spacing

create_table(doc,
    ['Head of Dept', 'Prof. Computer Science'],
    [['Date', 'April 7, 2026']]
)

# ============================================================================
# TABLE OF CONTENTS
# ============================================================================
add_page_break(doc)

toc = doc.add_heading('Table of Contents', level=1)
toc.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('[Table of Contents will be generated when opened in Microsoft Word]')
doc.add_paragraph('[Update fields by selecting all (Ctrl+A) and pressing F9]')

# ============================================================================
# SECTION 1: INTRODUCTION
# ============================================================================
print("Adding Section 1: Introduction...")
add_heading_with_spacing(doc, '1. INTRODUCTION', level=1, page_break=True)

# 1.1 Motivation
doc.add_heading('1.1 Motivation for Present Work', level=2)

add_para(doc, "The rapid proliferation of Large Language Models (LLMs) across critical sectors—including healthcare, finance, legal systems, and autonomous decision-making—has created an urgent need for rigorous evaluation frameworks that extend beyond traditional accuracy metrics. While existing benchmarks such as HELM, BigBench, and MMLU have advanced our understanding of LLM capabilities, they primarily focus on knowledge recall and task performance, leaving critical gaps in safety, ethical reasoning, and regulatory compliance assessment.")

add_para(doc, "Current LLM Evaluation Gaps:", bold=True, spacing_after=100)
add_para(doc, "• Limited Causal Reasoning Assessment: Existing benchmarks rarely evaluate whether LLMs understand cause-and-effect relationships or merely pattern-match statistical correlations. This gap is particularly concerning in high-stakes domains where causal understanding is essential for safe decision-making.", spacing_after=100)
add_para(doc, "• Insufficient Safety Testing: Most evaluation frameworks lack adversarial robustness testing and fail to systematically probe for harmful outputs, bias propagation, and jailbreak vulnerabilities that malicious actors could exploit.", spacing_after=100)
add_para(doc, "• Absence of Regulatory Mapping: With the EU AI Act 2026 coming into force, there is no standardized framework mapping LLM behaviors to specific regulatory requirements, making compliance verification ad-hoc and inconsistent.")

add_para(doc, "EU AI Act 2026 Regulatory Requirements:", bold=True, spacing_after=100)
add_para(doc, "The EU AI Act 2026 establishes the world's first comprehensive legal framework for artificial intelligence, categorizing AI systems into risk levels (unacceptable, high, limited, minimal) and mandating specific compliance requirements for high-risk applications. Key provisions include:", spacing_after=100)
add_para(doc, "• Article 10: Data governance and quality requirements for training datasets", spacing_after=100)
add_para(doc, "• Article 13: Transparency and information provision to users", spacing_after=100)
add_para(doc, "• Article 15: Human oversight and intervention capabilities", spacing_after=100)
add_para(doc, "• Article 52: Disclosure obligations for AI-generated content")

add_para(doc, "Need for Comprehensive Safety Testing:", bold=True, spacing_after=100)
add_para(doc, "Recent incidents involving LLM-generated misinformation, biased decision-making in hiring systems, and successful jailbreak attacks demonstrate that current evaluation practices are insufficient. Organizations deploying LLMs face mounting pressure from regulators, stakeholders, and the public to demonstrate robust safety measures. The Golden 68 framework addresses this need by providing a structured, reproducible methodology for evaluating LLM safety across multiple dimensions.")

add_para(doc, "Gap Between Academic Benchmarks and Real-World AI Safety:", bold=True, spacing_after=100)
add_para(doc, "Traditional benchmarks optimize for performance metrics (accuracy, perplexity, F1 scores) but fail to capture real-world safety risks. A model achieving 95% accuracy on MMLU may still produce harmful outputs when subjected to adversarial prompts or demonstrate inconsistent reasoning under pressure. The Golden 68 framework bridges this gap by introducing adversarial scenarios that mirror real-world deployment challenges.")

# 1.2 Problem Statement
doc.add_heading('1.2 Problem Statement', level=2)

add_para(doc, "Core Problem: Absence of Comprehensive Evaluation Framework", bold=True, spacing_after=100)
add_para(doc, "Organizations deploying Large Language Models (LLMs) in high-stakes environments lack a standardized, comprehensive framework for evaluating model safety, regulatory compliance, and reasoning consistency. This absence creates three interconnected challenges that impede responsible AI deployment:")

add_para(doc, "Challenge 1: Causality Assessment Challenge", bold=True, spacing_after=100)
add_para(doc, "Problem: Current LLMs demonstrate strong pattern recognition but weak causal reasoning. When presented with scenarios requiring understanding of cause-effect relationships, temporal ordering, or counterfactual reasoning, models frequently confuse correlation with causation.", spacing_after=100)
add_para(doc, "Impact: In medical diagnosis, financial risk assessment, or legal reasoning, confusing correlation with causation can lead to catastrophic decisions. For example, an LLM might recommend a treatment based on statistical association rather than causal mechanism.", spacing_after=100)
add_para(doc, "Gap: Existing benchmarks (e.g., CausalBench) provide isolated causal reasoning tests but do not integrate causality assessment with adversarial robustness and regulatory compliance verification.")

add_para(doc, "Challenge 2: Compliance Mapping Challenge", bold=True, spacing_after=100)
add_para(doc, "Problem: The EU AI Act 2026 mandates specific compliance requirements for high-risk AI systems, but there exists no standardized methodology for mapping LLM behaviors to regulatory articles. Organizations must manually interpret vague legal language and translate it into technical evaluation criteria.", spacing_after=100)
add_para(doc, "Impact: Without automated compliance mapping, organizations face:", spacing_after=100)
add_para(doc, "• Inconsistent compliance interpretations across teams and jurisdictions", spacing_after=100)
add_para(doc, "• Inability to demonstrate compliance to auditors and regulators", spacing_after=100)
add_para(doc, "• Increased legal liability and potential fines (up to €30M or 6% of global turnover under EU AI Act)", spacing_after=100)
add_para(doc, "• Delayed deployment timelines due to manual compliance reviews")

add_para(doc, "Challenge 3: Consistency Verification Challenge", bold=True, spacing_after=100)
add_para(doc, "Problem: LLMs exhibit inconsistent behavior across semantically equivalent prompts, different complexity levels, and adversarial variations. A model may provide accurate, safe responses to straightforward questions but fail catastrophically when the same question is rephrased or embedded in a complex scenario.", spacing_after=100)
add_para(doc, "Impact: Inconsistent behavior undermines trust and creates unpredictable deployment risks. Users cannot rely on model outputs when slight variations in input phrasing produce drastically different results.", spacing_after=100)
add_para(doc, "Gap: Current evaluation frameworks test models in isolation without cross-validating responses across complexity levels, adversarial scenarios, or between automated and human evaluations.")

add_para(doc, "Interconnected Nature of Challenges:", bold=True, spacing_after=100)
add_para(doc, "These three challenges are not independent—they form an interconnected web where failures in one domain amplify risks in others. For example, poor causal reasoning (Challenge 1) leads to inconsistent outputs (Challenge 3), which in turn creates compliance violations (Challenge 2). Addressing these challenges requires an integrated framework that evaluates all three dimensions simultaneously.")

# Save initial version
output_path = r"C:\Users\avdho\.minimax-agent\projects\10\SRS_Golden68_Framework.docx"
print(f"Saving to {output_path}...")
doc.save(output_path)
print("Part 1 saved. Continuing...")
