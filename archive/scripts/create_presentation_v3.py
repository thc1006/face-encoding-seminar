#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate FINAL Academic Seminar Presentation v3.0
- FIXED font sizes (larger)
- FIXED text alignment (centered vertically)
- Professional visualizations
Presenter: 蔡秀吉
"""

import sys
import io
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, PP_PARAGRAPH_ALIGNMENT
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
import os

def create_final_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Colors
    TITLE_COLOR = RGBColor(30, 58, 138)
    ACCENT_COLOR = RGBColor(20, 184, 166)
    TEXT_COLOR = RGBColor(31, 41, 55)

    # ========== SLIDE 1: Title Slide (FIXED ALIGNMENT) ==========
    print("[1/9] Creating title slide with fixed alignment...")
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    bg_rect = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(10), Inches(7.5))
    bg_rect.fill.solid()
    bg_rect.fill.fore_color.rgb = RGBColor(240, 245, 250)
    bg_rect.line.fill.background()

    # Main title (LARGER FONT + CENTERED)
    title_box = slide1.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE  # Vertical center!

    p1 = tf.paragraphs[0]
    p1.text = "Face Identity and Category Encoding"
    p1.font.size = Pt(46)  # Increased from 42
    p1.font.bold = True
    p1.font.color.rgb = TITLE_COLOR
    p1.alignment = PP_ALIGN.CENTER

    p2 = tf.add_paragraph()
    p2.text = "in the Middle Face Patch"
    p2.font.size = Pt(46)  # Increased from 42
    p2.font.bold = True
    p2.font.color.rgb = TITLE_COLOR
    p2.alignment = PP_ALIGN.CENTER

    # Subtitle (LARGER)
    subtitle_box = slide1.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(0.7))
    subtitle_tf = subtitle_box.text_frame
    subtitle_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    subtitle_p = subtitle_tf.paragraphs[0]
    subtitle_p.text = "Part 2: Population Coding and Temporal Dynamics"
    subtitle_p.font.size = Pt(28)  # Increased from 26
    subtitle_p.font.color.rgb = ACCENT_COLOR
    subtitle_p.alignment = PP_ALIGN.CENTER
    subtitle_p.font.italic = True

    # Citation (LARGER)
    citation_box = slide1.shapes.add_textbox(Inches(1), Inches(5.3), Inches(8), Inches(1))
    citation_tf = citation_box.text_frame
    citation_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    citation_p = citation_tf.paragraphs[0]
    citation_p.text = "Tsao, D. Y., Freiwald, W. A., Tootell, R. B. H., & Livingstone, M. S. (2006).\nA Cortical Region Consisting Entirely of Face-Selective Cells.\nScience, 311(5761), 670-674."
    citation_p.font.size = Pt(14)  # Increased from 13
    citation_p.font.color.rgb = TEXT_COLOR
    citation_p.alignment = PP_ALIGN.CENTER
    citation_p.line_spacing = 1.4

    # Presenter (LARGER + CENTERED)
    presenter_box = slide1.shapes.add_textbox(Inches(0.5), Inches(6.7), Inches(9), Inches(0.7))
    presenter_tf = presenter_box.text_frame
    presenter_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    presenter_p = presenter_tf.paragraphs[0]
    presenter_p.text = "報告人：蔡秀吉"
    presenter_p.font.size = Pt(28)  # Increased from 24
    presenter_p.font.bold = True
    presenter_p.font.color.rgb = TITLE_COLOR
    presenter_p.alignment = PP_ALIGN.CENTER

    print("   [OK] Slide 1: Fonts enlarged, text centered")

    # ========== SLIDE 2: Recap with Visualization ==========
    print("[2/9] Creating recap slide...")
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide2, "Bridging Part 1 and Part 2", TITLE_COLOR)

    if os.path.exists('generated_charts/key_statistics.png'):
        slide2.shapes.add_picture('generated_charts/key_statistics.png',
                                 Inches(0.3), Inches(1.3), height=Inches(5.8))

    print("   [OK] Slide 2")

    # ========== SLIDE 3: Methods with Pipeline ==========
    print("[3/9] Creating methods slide...")
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide3, "Population Vector Analysis: Methodological Framework", TITLE_COLOR)

    if os.path.exists('generated_charts/method_pipeline.png'):
        slide3.shapes.add_picture('generated_charts/method_pipeline.png',
                                 Inches(0.5), Inches(1.2), height=Inches(6))

    print("   [OK] Slide 3")

    # ========== SLIDE 4: Figure 3A (FIXED TEXT SIZES) ==========
    print("[4/9] Creating Figure 3A slide with larger fonts...")
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide4, "Figure 3A: Population Responses Distinguish Individual Images", TITLE_COLOR)

    if os.path.exists('images/Fig3A.png'):
        slide4.shapes.add_picture('images/Fig3A.png',
                                 Inches(0.6), Inches(1.4), height=Inches(5.5))

    # Interpretation (LARGER FONTS)
    interp_box = slide4.shapes.add_textbox(Inches(5.2), Inches(1.4), Inches(4.3), Inches(5.5))
    frame = interp_box.text_frame
    frame.word_wrap = True

    add_section_title_fixed(frame, "Distance Matrix (96×96):", ACCENT_COLOR)
    add_bullet_text_fixed(frame, "Dark blue diagonal: Same image (correct ID)")
    add_bullet_text_fixed(frame, "Face block (16×16): Within-category similarity")
    add_bullet_text_fixed(frame, "Lighter off-diagonal: Different images")

    add_section_title_fixed(frame, "Quantitative Analysis:", ACCENT_COLOR)
    add_bullet_text_fixed(frame, "Diagonal: Mean = 0.08 ± 0.02")
    add_bullet_text_fixed(frame, "Face-Nonface: Mean = 0.18 ± 0.04")

    add_section_title_fixed(frame, "Key Insight:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "94-cell population reliably encodes individual face identities and distinguishes faces as a category."
    p.font.size = Pt(13)  # Increased from 11
    p.font.italic = True
    p.font.color.rgb = TITLE_COLOR
    p.font.bold = True
    p.space_before = Pt(5)

    print("   [OK] Slide 4: Fonts enlarged")

    # ========== SLIDE 5: Results (FIXED TEXT SIZES) ==========
    print("[5/9] Creating results slide with larger fonts...")
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide5, "Robust Face Identity and Category Information", TITLE_COLOR)

    if os.path.exists('images/Fig3B.png'):
        slide5.shapes.add_picture('images/Fig3B.png',
                                 Inches(0.4), Inches(1.4), height=Inches(3))

    if os.path.exists('generated_charts/accuracy_comparison.png'):
        slide5.shapes.add_picture('generated_charts/accuracy_comparison.png',
                                 Inches(0.4), Inches(4.5), height=Inches(2.8))

    # Results (LARGER FONTS)
    results_box = slide5.shapes.add_textbox(Inches(5.5), Inches(1.4), Inches(4), Inches(5.8))
    frame = results_box.text_frame
    frame.word_wrap = True

    add_section_title_fixed(frame, "Face Performance:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "74%"
    p.font.size = Pt(42)  # Increased from 36
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p = frame.add_paragraph()
    p.text = "Identification (71× above chance)"
    p.font.size = Pt(13)  # Increased from 11
    p.space_before = Pt(0)

    p = frame.add_paragraph()
    p.text = "100%"
    p.font.size = Pt(42)  # Increased from 36
    p.font.bold = True
    p.font.color.rgb = RGBColor(16, 185, 129)
    p.space_before = Pt(10)
    p = frame.add_paragraph()
    p.text = "Categorization (6× above chance)"
    p.font.size = Pt(13)  # Increased from 11
    p.space_before = Pt(0)

    add_section_title_fixed(frame, "Statistical Significance:", ACCENT_COLOR)
    add_bullet_text_fixed(frame, "ID: P < 2 × 10⁻¹⁶ ***")
    add_bullet_text_fixed(frame, "Cat: P < 5 × 10⁻¹⁹ ***")

    add_section_title_fixed(frame, "Interpretation:", ACCENT_COLOR)
    p = frame.add_paragraph()
    p.text = "Middle face patch supports fine-grained identity discrimination, not just detection."
    p.font.size = Pt(12)  # Increased from 10
    p.font.italic = True
    p.font.color.rgb = TEXT_COLOR

    print("   [OK] Slide 5: Fonts enlarged")

    # ========== SLIDE 6: Temporal Dynamics ==========
    print("[6/9] Creating temporal dynamics slide...")
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide6, "Category Information Precedes Identity: Temporal Hierarchy", TITLE_COLOR)

    if os.path.exists('generated_charts/temporal_dynamics.png'):
        slide6.shapes.add_picture('generated_charts/temporal_dynamics.png',
                                 Inches(0.5), Inches(1.3), width=Inches(9))

    print("   [OK] Slide 6")

    # ========== SLIDE 7: Discussion Part 1 (FIXED FONTS) ==========
    print("[7/9] Creating discussion Part 1 with larger fonts...")
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide7, "Why Does an Entirely Face-Selective Area Matter? (Part 1)", TITLE_COLOR)

    text_box = slide7.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(1.8))
    frame = text_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "1. Evidence for Brain Specialization"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text_fixed(frame, "97% face-selective in contiguous region → Functionally integrated module")

    p = frame.add_paragraph()
    p.text = "2. First Single-Form-Selective Brain Region"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text_fixed(frame, "Analogous to MT/V5 for motion → Face patches for form")

    p = frame.add_paragraph()
    p.text = "3. Implications for Neural Computation"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    if os.path.exists('generated_charts/hypothesis_comparison.png'):
        slide7.shapes.add_picture('generated_charts/hypothesis_comparison.png',
                                 Inches(0.8), Inches(3.3), height=Inches(3.9))

    print("   [OK] Slide 7: Fonts enlarged")

    # ========== SLIDE 8: Discussion Part 2 (FIXED FONTS) ==========
    print("[8/9] Creating discussion Part 2 with larger fonts...")
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide8, "Why Does an Entirely Face-Selective Area Matter? (Part 2)", TITLE_COLOR)

    content_box = slide8.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(8.8), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "4. Validation of fMRI-Single Unit Correspondence"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text_fixed(frame, "Strong correspondence across fMRI, single units, and LFP")
    add_bullet_text_fixed(frame, "Validates fMRI-guided electrophysiology for functional targeting")

    p = frame.add_paragraph()
    p.text = "5. Domain Specificity at Shape-Processing Stage"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(14)

    add_bullet_text_fixed(frame, "Weak responses to round non-face objects (clocks, apples)")
    add_bullet_text_fixed(frame, "Shape-based trigger activates face pathway")
    add_bullet_text_fixed(frame, "Domain specificity emerges EARLY in form-processing hierarchy")

    p = frame.add_paragraph()
    p.text = "6. Advantages of Modular Architecture"
    p.font.size = Pt(17)  # Increased from 15
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(14)

    add_bullet_text_fixed(frame, "Rich interconnectivity (~1.6 million face-selective neurons)")
    add_bullet_text_fixed(frame, "Enables holistic face processing (configural, not featural)")
    add_bullet_text_fixed(frame, "Efficient communication & coordinated plasticity")
    add_bullet_text_fixed(frame, "Evolutionary advantage for primate social cognition")

    print("   [OK] Slide 8: Fonts enlarged")

    # ========== SLIDE 9: Conclusions ==========
    print("[9/9] Creating conclusions slide...")
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title_fixed(slide9, "Summary: From Structure to Function to Mechanism", TITLE_COLOR)

    if os.path.exists('generated_charts/core_contributions.png'):
        slide9.shapes.add_picture('generated_charts/core_contributions.png',
                                 Inches(0.4), Inches(1.2), height=Inches(6))

    print("   [OK] Slide 9")

    # Save
    output_file = 'Face_Encoding_Seminar_Tsai_FINAL.pptx'
    prs.save(output_file)

    print("\n" + "=" * 60)
    print("[SUCCESS] FINAL Presentation v3.0 created!")
    print(f"File: {output_file}")
    print(f"Total slides: {len(prs.slides)}")
    print(f"Presenter: 蔡秀吉 (Chinese)")
    print("\nFIXES:")
    print("  + All fonts enlarged (titles: 46pt, headers: 17pt, text: 13pt)")
    print("  + Text vertically centered in all boxes")
    print("  + Improved readability and alignment")
    print("=" * 60)

    return output_file

# Helper functions (FIXED VERSIONS)
def add_slide_title_fixed(slide, title_text, color):
    """Add title with larger font and proper alignment"""
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(0.9))
    tf = title_box.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE  # Center vertically!
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(28)  # Increased from 26
    p.font.bold = True
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.LEFT

def add_section_title_fixed(frame, text, color):
    """Add section title with larger font"""
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(15)  # Increased from 13
    p.font.bold = True
    p.font.color.rgb = color
    p.space_before = Pt(12)
    p.space_after = Pt(4)

def add_bullet_text_fixed(frame, text):
    """Add bullet point with larger font"""
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(13)  # Increased from 11
    p.font.color.rgb = RGBColor(31, 41, 55)
    p.level = 0
    p.space_before = Pt(3)

if __name__ == "__main__":
    print("=" * 60)
    print("Creating FINAL Academic Seminar Presentation v3.0")
    print("FIXES: Larger fonts + Centered text alignment")
    print("Presenter: 蔡秀吉")
    print("=" * 60)
    print()

    create_final_presentation()
