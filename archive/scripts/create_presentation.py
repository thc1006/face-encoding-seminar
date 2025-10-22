#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Academic Seminar Presentation
Based on: Tsao et al., 2006 - Part 2: Face Identity and Category Encoding
Presenter: Tsai Hsiu-Chi
"""

import sys
import io
# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_AUTO_SIZE
from pptx.dml.color import RGBColor
import os

def create_presentation():
    # Create presentation object
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Define colors
    TITLE_COLOR = RGBColor(30, 58, 138)  # Dark blue #1E3A8A
    ACCENT_COLOR = RGBColor(20, 184, 166)  # Teal
    TEXT_COLOR = RGBColor(31, 41, 55)  # Dark gray

    # ========== SLIDE 1: Title Slide ==========
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # Add title
    title_box = slide1.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True

    p1 = title_frame.paragraphs[0]
    p1.text = "Face Identity and Category Encoding"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = TITLE_COLOR
    p1.alignment = PP_ALIGN.CENTER

    p2 = title_frame.add_paragraph()
    p2.text = "in the Middle Face Patch"
    p2.font.size = Pt(44)
    p2.font.bold = True
    p2.font.color.rgb = TITLE_COLOR
    p2.alignment = PP_ALIGN.CENTER

    # Add subtitle
    subtitle_box = slide1.shapes.add_textbox(Inches(0.5), Inches(3.7), Inches(9), Inches(0.6))
    subtitle_frame = subtitle_box.text_frame
    subtitle_p = subtitle_frame.paragraphs[0]
    subtitle_p.text = "Part 2: Population Coding and Temporal Dynamics"
    subtitle_p.font.size = Pt(28)
    subtitle_p.font.color.rgb = ACCENT_COLOR
    subtitle_p.alignment = PP_ALIGN.CENTER

    # Add citation
    citation_box = slide1.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(0.8))
    citation_frame = citation_box.text_frame
    citation_p = citation_frame.paragraphs[0]
    citation_p.text = "Tsao, D. Y., Freiwald, W. A., Tootell, R. B. H., & Livingstone, M. S. (2006).\nA Cortical Region Consisting Entirely of Face-Selective Cells. Science, 311(5761), 670-674."
    citation_p.font.size = Pt(14)
    citation_p.font.color.rgb = TEXT_COLOR
    citation_p.alignment = PP_ALIGN.CENTER

    # Add presenter
    presenter_box = slide1.shapes.add_textbox(Inches(0.5), Inches(6.7), Inches(9), Inches(0.5))
    presenter_frame = presenter_box.text_frame
    presenter_p = presenter_frame.paragraphs[0]
    presenter_p.text = "Presenter: 蔡秀吉"
    presenter_p.font.size = Pt(20)
    presenter_p.font.bold = True
    presenter_p.font.color.rgb = TEXT_COLOR
    presenter_p.alignment = PP_ALIGN.CENTER

    print("[OK] Slide 1: Title created")

    # ========== SLIDE 2: Recap & Research Questions ==========
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    add_slide_title(slide2, "From Detection to Recognition: Bridging Part 1 and Part 2", TITLE_COLOR)

    # Content - Left column (Part 1)
    left_box = slide2.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.5), Inches(5.5))
    left_frame = left_box.text_frame
    left_frame.word_wrap = True

    add_section_title(left_frame, "Part 1 Key Findings:", ACCENT_COLOR)
    add_bullet_text(left_frame, "fMRI Localization:")
    add_sub_bullet(left_frame, "Middle face patch at A6 (~16 mm²)")
    add_sub_bullet(left_frame, "Located in superior temporal sulcus")

    add_bullet_text(left_frame, "Single-Unit Recording:")
    add_sub_bullet(left_frame, "405 cells recorded, 97% face-selective")
    add_sub_bullet(left_frame, "FSI = 0.90 (M1), 0.87 (M2)")
    add_sub_bullet(left_frame, "Face-to-nonface ratio: 19:1 (M1), 14:1 (M2)")

    # Content - Right column (Part 2)
    right_box = slide2.shapes.add_textbox(Inches(5.2), Inches(1.3), Inches(4.3), Inches(5.5))
    right_frame = right_box.text_frame
    right_frame.word_wrap = True

    add_section_title(right_frame, "Part 2 Research Questions:", ACCENT_COLOR)

    p = right_frame.add_paragraph()
    p.text = "Question 1: Identity Discrimination"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(6)

    p = right_frame.add_paragraph()
    p.text = "Can these cells discriminate individual face identities?"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_COLOR
    p.level = 1

    p = right_frame.add_paragraph()
    p.text = "Question 2: Population Coding"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(10)

    p = right_frame.add_paragraph()
    p.text = "How is face information encoded at the population level?"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_COLOR
    p.level = 1

    p = right_frame.add_paragraph()
    p.text = "Question 3: Temporal Dynamics"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(10)

    p = right_frame.add_paragraph()
    p.text = "What is the temporal sequence of category vs. identity?"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_COLOR
    p.level = 1

    print("[OK] Slide 2: Recap & Questions created")

    # ========== SLIDE 3: Experimental Design ==========
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide3, "Population Vector Analysis: Methodological Framework", TITLE_COLOR)

    content_box = slide3.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    add_section_title(frame, "Cell Sample and Stimuli:", ACCENT_COLOR)
    add_bullet_text(frame, "N = 94 cells (subset of 405 total recorded)")
    add_bullet_text(frame, "Stimuli: 96 images (16 Faces, 16 Bodies, 16 Fruits, 16 Gadgets, 16 Hands, 16 Scrambled)")

    add_section_title(frame, "Analysis Pipeline:", ACCENT_COLOR)
    add_bullet_text(frame, "Step 1: Template Vector Construction (Training)")
    add_sub_bullet(frame, "4 trials × 94 cells → Average → Template Vector (94-dimensional)")
    add_sub_bullet(frame, "Repeat for each of 96 images → 96 Template Vectors")

    add_bullet_text(frame, "Step 2: Test Vector Generation (Testing)")
    add_sub_bullet(frame, "1 trial (5th) × 94 cells → Test Vector (96 test vectors)")

    add_bullet_text(frame, "Step 3: Distance Calculation")
    add_sub_bullet(frame, "Euclidean Distance: d = √[Σ(test_i - template_j)²]")
    add_sub_bullet(frame, "Creates 96 × 96 distance matrix")

    add_bullet_text(frame, "Step 4: Identification Algorithm")
    add_sub_bullet(frame, "Find template with MINIMUM distance → Correct if same image")

    add_bullet_text(frame, "Step 5: Categorization Algorithm")
    add_sub_bullet(frame, "Compute mean distance to each category → Select minimum")

    print("[OK] Slide 3: Experimental Design created")

    # ========== SLIDE 4: Figure 3A ==========
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide4, "Population Responses Distinguish Individual Images", TITLE_COLOR)

    # Add Figure 3A
    if os.path.exists('images/Fig3A.png'):
        left = Inches(0.8)
        top = Inches(1.5)
        height = Inches(4.5)
        slide4.shapes.add_picture('images/Fig3A.png', left, top, height=height)

    # Add interpretation
    interp_box = slide4.shapes.add_textbox(Inches(5.5), Inches(1.5), Inches(4), Inches(5))
    interp_frame = interp_box.text_frame
    interp_frame.word_wrap = True

    add_section_title(interp_frame, "Key Visual Features:", ACCENT_COLOR)
    add_bullet_text(interp_frame, "Dark blue diagonal: Same image (correct ID)")
    add_bullet_text(interp_frame, "Face block (16×16): Within-category similarity")
    add_bullet_text(interp_frame, "Lighter off-diagonal: Different images")

    add_section_title(interp_frame, "Key Insight:", ACCENT_COLOR)
    p = interp_frame.add_paragraph()
    p.text = "94-cell population reliably encodes individual face identities and distinguishes faces as a category."
    p.font.size = Pt(12)
    p.font.italic = True
    p.font.color.rgb = TEXT_COLOR
    p.space_before = Pt(6)

    print("[OK] Slide 4: Figure 3A created")

    # ========== SLIDE 5: Figure 3B - Results ==========
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide5, "Robust Face Identity and Category Information", TITLE_COLOR)

    # Add Figure 3B
    if os.path.exists('images/Fig3B.png'):
        left = Inches(0.5)
        top = Inches(1.5)
        height = Inches(3.8)
        slide5.shapes.add_picture('images/Fig3B.png', left, top, height=height)

    # Add results
    results_box = slide5.shapes.add_textbox(Inches(5.5), Inches(1.5), Inches(4), Inches(5))
    results_frame = results_box.text_frame
    results_frame.word_wrap = True

    add_section_title(results_frame, "Quantitative Results:", ACCENT_COLOR)

    p = results_frame.add_paragraph()
    p.text = "Faces:"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text(results_frame, "Identification: 74% ± 2%")
    add_bullet_text(results_frame, "Categorization: 100% ± 0%")

    p = results_frame.add_paragraph()
    p.text = "Statistical Significance:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEXT_COLOR
    p.space_before = Pt(8)

    add_bullet_text(results_frame, "Faces vs. Non-faces (ID): P < 2×10⁻¹⁶")
    add_bullet_text(results_frame, "Faces vs. Non-faces (Cat): P < 5×10⁻¹⁹")

    p = results_frame.add_paragraph()
    p.text = "Key Insight:"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_COLOR
    p.space_before = Pt(8)

    p = results_frame.add_paragraph()
    p.text = "Middle face patch supports fine-grained identity discrimination, not just face detection."
    p.font.size = Pt(11)
    p.font.italic = True
    p.font.color.rgb = TEXT_COLOR

    print("[OK] Slide 5: Figure 3B Results created")

    # ========== SLIDE 6: Temporal Dynamics ==========
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide6, "Category Information Precedes Identity: Temporal Hierarchy", TITLE_COLOR)

    content_box = slide6.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    add_section_title(frame, "50-ms Sliding Window Analysis:", ACCENT_COLOR)

    # Key findings
    p = frame.add_paragraph()
    p.text = "Categorization Peak: 133 ms (100% accuracy)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(220, 38, 38)  # Red
    p.space_before = Pt(8)

    p = frame.add_paragraph()
    p.text = "Identification Peak: 192 ms (74% accuracy)"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RGBColor(37, 99, 235)  # Blue
    p.space_before = Pt(6)

    p = frame.add_paragraph()
    p.text = "Time Difference: ~59 ms"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_COLOR
    p.space_before = Pt(6)

    add_section_title(frame, "Biological Interpretation:", ACCENT_COLOR)
    add_bullet_text(frame, "Early processing (50-133 ms): Coarse category-level features")
    add_sub_bullet(frame, "Basic face configuration (eyes, nose, mouth arrangement)")

    add_bullet_text(frame, "Late processing (133-192 ms): Fine identity-level features")
    add_sub_bullet(frame, "Detailed facial metrics (eye spacing, nose width)")

    add_section_title(frame, "Consistency with Literature:", ACCENT_COLOR)
    add_bullet_text(frame, "Anterior STS study (Sugase et al., 1999): ~51 ms separation")
    add_bullet_text(frame, "Current study: ~59 ms separation → Strong agreement")

    print("[OK] Slide 6: Temporal Dynamics created")

    # ========== SLIDE 7: Discussion Part 1 ==========
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide7, "Why Does an Entirely Face-Selective Area Matter? (Part 1)", TITLE_COLOR)

    content_box = slide7.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "Point 1: Evidence for Brain Specialization"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text(frame, "97% face-selective cells in contiguous ~16 mm² region")
    add_bullet_text(frame, "Domain-specific neural architecture (not distributed)")

    p = frame.add_paragraph()
    p.text = "Point 2: First Single-Form-Selective Brain Region"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Previously: Feature-selective areas (V1: orientation, V4: color)")
    add_bullet_text(frame, "Never before: Area selective for single visual form")
    add_bullet_text(frame, "Analogous status to MT/V5 for motion processing")

    p = frame.add_paragraph()
    p.text = "Point 3: Implications for Neural Computation"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Hypothesis A: Pre-selective input architecture")
    add_sub_bullet(frame, "Upstream areas already face-selective")

    add_bullet_text(frame, "Hypothesis B: In situ one-step generation")
    add_sub_bullet(frame, "Powerful local computation generates selectivity")

    print("[OK] Slide 7: Discussion Part 1 created")

    # ========== SLIDE 8: Discussion Part 2 ==========
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide8, "Why Does an Entirely Face-Selective Area Matter? (Part 2)", TITLE_COLOR)

    content_box = slide8.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    p = frame.paragraphs[0]
    p.text = "Point 4: fMRI-Single Unit Correspondence"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR

    add_bullet_text(frame, "Strong correspondence across fMRI, single units, and LFP")
    add_bullet_text(frame, "Validates fMRI-guided electrophysiology")

    p = frame.add_paragraph()
    p.text = "Point 5: Domain Specificity at Shape-Processing Stage"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Weak responses to round non-face objects (clocks, apples)")
    add_bullet_text(frame, "Shape-based trigger (not semantic category)")
    add_bullet_text(frame, "Domain specificity emerges early in form-processing hierarchy")

    p = frame.add_paragraph()
    p.text = "Point 6: Advantages of Modular Architecture"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = TITLE_COLOR
    p.space_before = Pt(12)

    add_bullet_text(frame, "Rich interconnectivity (~1.6 million face-selective neurons)")
    add_bullet_text(frame, "Enables holistic face processing (configural processing)")
    add_bullet_text(frame, "Efficient communication and coordinated plasticity")
    add_bullet_text(frame, "Evolutionary advantage for primate social cognition")

    print("[OK] Slide 8: Discussion Part 2 created")

    # ========== SLIDE 9: Conclusions ==========
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide9, "Summary: From Structure to Function to Mechanism", TITLE_COLOR)

    content_box = slide9.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(9), Inches(5.7))
    frame = content_box.text_frame
    frame.word_wrap = True

    add_section_title(frame, "Core Contributions:", ACCENT_COLOR)
    add_bullet_text(frame, "1. Functional validation: Detection → Recognition (74% ID, 100% Cat)")
    add_bullet_text(frame, "2. Population coding: 94 cells sufficient for robust identification")
    add_bullet_text(frame, "3. Temporal hierarchy: Category (133ms) → Identity (192ms), ~60ms separation")
    add_bullet_text(frame, "4. Neural substrate: First area entirely dedicated to single visual form")

    add_section_title(frame, "Theoretical Implications:", ACCENT_COLOR)
    add_bullet_text(frame, "Strong evidence for modular face processing")
    add_bullet_text(frame, "fMRI-electrophysiology bridge established")
    add_bullet_text(frame, "Coarse-to-fine temporal hierarchy confirmed")

    add_section_title(frame, "Future Directions:", ACCENT_COLOR)
    add_bullet_text(frame, "Functional roles of other face patches (anterior, posterior)")
    add_bullet_text(frame, "Cross-species translation (human FFA ↔ macaque middle patch)")
    add_bullet_text(frame, "Extended face dimensions (expression, view, familiarity)")

    # Take-home message
    msg_box = slide9.shapes.add_textbox(Inches(1), Inches(6.2), Inches(8), Inches(0.8))
    msg_frame = msg_box.text_frame
    msg_frame.word_wrap = True
    p = msg_frame.paragraphs[0]
    p.text = "Take-Home Message: The middle face patch supports fine-grained identity discrimination through population coding, with category and identity information unfolding sequentially over a ~60-ms temporal window."
    p.font.size = Pt(11)
    p.font.italic = True
    p.font.color.rgb = TITLE_COLOR
    p.alignment = PP_ALIGN.CENTER

    # Thank you
    thanks_box = slide9.shapes.add_textbox(Inches(3.5), Inches(7), Inches(3), Inches(0.4))
    thanks_frame = thanks_box.text_frame
    thanks_p = thanks_frame.paragraphs[0]
    thanks_p.text = "Thank You - Questions?"
    thanks_p.font.size = Pt(24)
    thanks_p.font.bold = True
    thanks_p.font.color.rgb = ACCENT_COLOR
    thanks_p.alignment = PP_ALIGN.CENTER

    print("[OK] Slide 9: Conclusions created")

    # Save presentation
    output_file = 'Face_Encoding_Seminar_Tsai.pptx'
    prs.save(output_file)
    print(f"\n[SUCCESS] Presentation saved as: {output_file}")
    print(f"   Total slides: {len(prs.slides)}")
    print(f"   Presenter: Tsai Hsiu-Chi")

    return output_file

# Helper functions
def add_slide_title(slide, title_text, color):
    """Add title to slide"""
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_p = title_frame.paragraphs[0]
    title_p.text = title_text
    title_p.font.size = Pt(28)
    title_p.font.bold = True
    title_p.font.color.rgb = color
    title_p.alignment = PP_ALIGN.LEFT

def add_section_title(frame, text, color):
    """Add section title in frame"""
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = color
    p.space_before = Pt(10)
    p.space_after = Pt(4)

def add_bullet_text(frame, text):
    """Add bullet point"""
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(31, 41, 55)
    p.level = 0
    p.space_before = Pt(3)

def add_sub_bullet(frame, text):
    """Add sub-bullet point"""
    p = frame.add_paragraph()
    p.text = text
    p.font.size = Pt(11)
    p.font.color.rgb = RGBColor(55, 65, 81)
    p.level = 1
    p.space_before = Pt(2)

if __name__ == "__main__":
    print("=" * 60)
    print("Creating Academic Seminar Presentation")
    print("Topic: Face Identity and Category Encoding (Tsao et al., 2006)")
    print("Presenter: Tsai Hsiu-Chi")
    print("=" * 60)
    print()

    output_file = create_presentation()

    print()
    print("=" * 60)
    print("[SUCCESS] Presentation created successfully!")
    print(f"File: {output_file}")
    print("=" * 60)
