#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate ENHANCED Academic Seminar Presentation v2.0
With professional visualizations and optimized layouts
Presenter: 蔡秀吉
"""

import sys
import io
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

def create_enhanced_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Colors
    TITLE_COLOR = RGBColor(30, 58, 138)
    ACCENT_COLOR = RGBColor(20, 184, 166)
    TEXT_COLOR = RGBColor(31, 41, 55)

    # ========== SLIDE 1: Title Slide (ENHANCED) ==========
    print("[1/9] Creating enhanced title slide...")
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])

    # Add gradient background effect (using shapes)
    bg_rect = slide1.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5)
    )
    bg_rect.fill.solid()
    bg_rect.fill.fore_color.rgb = RGBColor(240, 245, 250)
    bg_rect.line.fill.background()

    # Main title
    title_box = slide1.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.text = "Face Identity and Category Encoding"
    p1.font.size = Pt(42)
    p1.font.bold = True
    p1.font.color.rgb = TITLE_COLOR
    p1.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "in the Middle Face Patch"
    p2.font.size = Pt(42)
    p2.font.bold = True
    p2.font.color.rgb = TITLE_COLOR
    p2.alignment = PP_ALIGN.CENTER

    # Subtitle
    subtitle_box = slide1.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(0.6))
    subtitle_p = subtitle_box.text_frame.paragraphs[0]
    subtitle_p.text = "Part 2: Population Coding and Temporal Dynamics"
    subtitle_p.font.size = Pt(26)
    subtitle_p.font.color.rgb = ACCENT_COLOR
    subtitle_p.alignment = PP_ALIGN.CENTER
    subtitle_p.font.italic = True

    # Citation
    citation_box = slide1.shapes.add_textbox(Inches(1), Inches(5.2), Inches(8), Inches(0.9))
    citation_p = citation_box.text_frame.paragraphs[0]
    citation_p.text = "Tsao, D. Y., Freiwald, W. A., Tootell, R. B. H., & Livingstone, M. S. (2006).\nA Cortical Region Consisting Entirely of Face-Selective Cells.\nScience, 311(5761), 670-674."
    citation_p.font.size = Pt(13)
    citation_p.font.color.rgb = TEXT_COLOR
    citation_p.alignment = PP_ALIGN.CENTER
    citation_p.line_spacing = 1.3

    # Presenter (CHINESE)
    presenter_box = slide1.shapes.add_textbox(Inches(0.5), Inches(6.7), Inches(9), Inches(0.6))
    presenter_p = presenter_box.text_frame.paragraphs[0]
    presenter_p.text = "報告人：蔡秀吉"
    presenter_p.font.size = Pt(24)
    presenter_p.font.bold = True
    presenter_p.font.color.rgb = TITLE_COLOR
    presenter_p.alignment = PP_ALIGN.CENTER

    print("   [OK] Slide 1 created with Chinese presenter name")

    # ========== SLIDE 2: Recap with Visualization ==========
    print("[2/9] Creating recap slide with key statistics...")
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide2, "Bridging Part 1 and Part 2", TITLE_COLOR)

    # Add key_statistics.png (left side)
    if os.path.exists('generated_charts/key_statistics.png'):
        slide2.shapes.add_picture('generated_charts/key_statistics.png',
                                 Inches(0.3), Inches(1.3), height=Inches(5.8))

    print("   [OK] Slide 2 created with visualization")

    # ========== SLIDE 3: Methods with Pipeline Diagram ==========
    print("[3/9] Creating methods slide with pipeline diagram...")
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide3, "Population Vector Analysis: Methodological Framework", TITLE_COLOR)

    # Add method_pipeline.png
    if os.path.exists('generated_charts/method_pipeline.png'):
        slide3.shapes.add_picture('generated_charts/method_pipeline.png',
                                 Inches(0.5), Inches(1.2), height=Inches(6))

    print("   [OK] Slide 3 created with pipeline diagram")

    # ========== SLIDE 4: Figure 3A (ENHANCED) ==========
    print("[4/9] Creating Figure 3A slide...")
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide4, "Figure 3A: Population Responses Distinguish Individual Images", TITLE_COLOR)

    # Add Figure 3A (larger)
    if os.path.exists('images/Fig3A.png'):
        slide4.shapes.add_picture('images/Fig3A.png',
                                 Inches(0.6), Inches(1.4), height=Inches(5.5))

    # Key interpretation (right side)
    interp_box = slide4.shapes.add_textbox(Inches(5.2), Inches(1.4), Inches(4.3), Inches(5.5))
    frame = interp_box.text_frame
    frame.word_wrap = True

    add_section_title(frame, "Distance Matrix (96×96):", ACCENT_COLOR)
    add_bullet_text(frame, "Dark blue diagonal: Same image (correct identification)")
    add_bullet_text(frame, "Face block (16×16, top-left): Within-category similarity")
    add_bullet_text(frame, "Lighter off-diagonal: Different images (confusion)")

    add_section_title(frame, "Quantitative Analysis:", ACCENT_COLOR)
    add_bullet_text(frame, "Diagonal: Mean = 0.08 ± 0.02")
    add_bullet_text(frame, "Face-Nonface: Mean = 0.18 ± 0.04")

    add_section_title(frame, "Key Insight:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "94-cell population reliably encodes individual face identities and distinguishes faces as a category."
    p.font.size = Pt(11)
    p.font.italic = True
    p.font.color.rgb = TITLE_COLOR
    p.font.bold = True
    p.space_before = Pt(4)

    print("   [OK] Slide 4 created with enhanced annotations")

    # ========== SLIDE 5: Results with Bar Chart ==========
    print("[5/9] Creating results slide with bar chart...")
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide5, "Robust Face Identity and Category Information", TITLE_COLOR)

    # Two column layout
    # Left: Figure 3B
    if os.path.exists('images/Fig3B.png'):
        slide5.shapes.add_picture('images/Fig3B.png',
                                 Inches(0.4), Inches(1.4), height=Inches(3))

    # Right: accuracy_comparison.png
    if os.path.exists('generated_charts/accuracy_comparison.png'):
        slide5.shapes.add_picture('generated_charts/accuracy_comparison.png',
                                 Inches(0.4), Inches(4.5), height=Inches(2.8))

    # Key results (right side)
    results_box = slide5.shapes.add_textbox(Inches(5.5), Inches(1.4), Inches(4), Inches(5.8))
    frame = results_box.text_frame
    frame.word_wrap = True

    add_section_title(frame, "Face Performance:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "74%"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p = frame.add_paragraph()
    p.text = "Identification (71× above chance)"
    p.font.size = Pt(11)
    p.space_before = Pt(0)

    p = frame.add_paragraph()
    p.text = "100%"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(16, 185, 129)
    p.space_before = Pt(8)
    p = frame.add_paragraph()
    p.text = "Categorization (6× above chance)"
    p.font.size = Pt(11)
    p.space_before = Pt(0)

    add_section_title(frame, "Statistical Significance:", ACCENT_COLOR)
    add_bullet_text(frame, "ID: P < 2 × 10⁻¹⁶ ***")
    add_bullet_text(frame, "Cat: P < 5 × 10⁻¹⁹ ***")

    add_section_title(frame, "Interpretation:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "Middle face patch supports fine-grained identity discrimination, not just detection."
    p.font.size = Pt(10)
    p.font.italic = True
    p.font.color.rgb = TEXT_COLOR

    print("   [OK] Slide 5 created with charts and stats")

    # ========== SLIDE 6: Temporal Dynamics with Timeline ==========
    print("[6/9] Creating temporal dynamics slide...")
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide6, "Category Information Precedes Identity: Temporal Hierarchy", TITLE_COLOR)

    # Add temporal_dynamics.png (large, centered)
    if os.path.exists('generated_charts/temporal_dynamics.png'):
        slide6.shapes.add_picture('generated_charts/temporal_dynamics.png',
                                 Inches(0.5), Inches(1.3), width=Inches(9))

    print("   [OK] Slide 6 created with timeline chart")

    # ========== SLIDE 7: Discussion Part 1 with Hypothesis Diagram ==========
    print("[7/9] Creating discussion Part 1 slide...")
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide7, "Why Does an Entirely Face-Selective Area Matter? (Part 1)", TITLE_COLOR)

    # Top text
    text_box = slide7.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(1.8))
    frame = text_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "1. Evidence for Brain Specialization"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text(frame, "97% face-selective in contiguous region → Functionally integrated module")

    p = frame.add_paragraph()
    p.text = "2. First Single-Form-Selective Brain Region"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(10)

    add_bullet_text(frame, "Analogous to MT/V5 for motion → Face patches for form")

    p = frame.add_paragraph()
    p.text = "3. Implications for Neural Computation"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(10)

    # Add hypothesis_comparison.png (bottom)
    if os.path.exists('generated_charts/hypothesis_comparison.png'):
        slide7.shapes.add_picture('generated_charts/hypothesis_comparison.png',
                                 Inches(0.8), Inches(3.3), height=Inches(3.9))

    print("   [OK] Slide 7 created with hypothesis diagram")

    # ========== SLIDE 8: Discussion Part 2 ==========
    print("[8/9] Creating discussion Part 2 slide...")
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide8, "Why Does an Entirely Face-Selective Area Matter? (Part 2)", TITLE_COLOR)

    content_box = slide8.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(8.8), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "4. Validation of fMRI-Single Unit Correspondence"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text(frame, "Strong correspondence across fMRI, single units, and LFP")
    add_bullet_text(frame, "Validates fMRI-guided electrophysiology for functional targeting")

    p = frame.add_paragraph()
    p.text = "5. Domain Specificity at Shape-Processing Stage"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Weak responses to round non-face objects (clocks, apples)")
    add_bullet_text(frame, "Shape-based trigger activates face pathway")
    add_bullet_text(frame, "Domain specificity emerges EARLY in form-processing hierarchy")

    p = frame.add_paragraph()
    p.text = "6. Advantages of Modular Architecture"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Rich interconnectivity (~1.6 million face-selective neurons)")
    add_bullet_text(frame, "Enables holistic face processing (configural, not featural)")
    add_bullet_text(frame, "Efficient communication & coordinated plasticity")
    add_bullet_text(frame, "Evolutionary advantage for primate social cognition")

    print("   [OK] Slide 8 created")

    # ========== SLIDE 9: Conclusions with Visual Summary ==========
    print("[9/9] Creating conclusions slide...")
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide9, "Summary: From Structure to Function to Mechanism", TITLE_COLOR)

    # Add core_contributions.png
    if os.path.exists('generated_charts/core_contributions.png'):
        slide9.shapes.add_picture('generated_charts/core_contributions.png',
                                 Inches(0.4), Inches(1.2), height=Inches(6))

    print("   [OK] Slide 9 created with visual summary")

    # Save
    output_file = 'Face_Encoding_Seminar_Tsai_ENHANCED.pptx'
    prs.save(output_file)

    print("\n" + "=" * 60)
    print("[SUCCESS] ENHANCED Presentation created!")
    print(f"File: {output_file}")
    print(f"Total slides: {len(prs.slides)}")
    print(f"Presenter: 蔡秀吉 (Chinese)")
    print("=" * 60)

    return output_file

# Helper functions
def add_slide_title(slide, title_text, color):
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.25), Inches(9), Inches(0.85))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.LEFT

def add_section_title(frame, text, color):
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_before = Pt(10)
    p.space_after = Pt(3)

def add_bullet_text(frame, text):
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(31, 41, 55)
    p.level = 0
    p.space_before = Pt(2)

if __name__ == "__main__":
    print("=" * 60)
    print("Creating ENHANCED Academic Seminar Presentation v2.0")
    print("With Professional Visualizations")
    print("Presenter: 蔡秀吉")
    print("=" * 60)
    print()

    create_enhanced_presentation()
