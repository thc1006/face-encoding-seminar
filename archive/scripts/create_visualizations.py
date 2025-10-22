#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create visualization charts for the presentation
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import numpy as np
import os

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['font.size'] = 12
plt.rcParams['font.weight'] = 'normal'
plt.rcParams['axes.labelweight'] = 'bold'

# Create output directory
os.makedirs('generated_charts', exist_ok=True)

# Define colors
FACE_COLOR = '#1E3A8A'  # Dark blue
ACCENT_COLOR = '#14B8A6'  # Teal
NONFACE_COLOR = '#9CA3AF'  # Gray
SUCCESS_COLOR = '#10B981'  # Green
HIGHLIGHT_COLOR = '#F59E0B'  # Orange

print("=" * 60)
print("Creating Visualization Charts")
print("=" * 60)

# ========== Chart 1: Accuracy Comparison Bar Chart ==========
print("\n[1/6] Creating accuracy comparison chart...")

fig, ax = plt.subplots(figsize=(10, 6))

categories = ['Faces', 'Bodies', 'Fruits', 'Gadgets', 'Hands', 'Scrambled']
identification = [74, 25, 18, 12, 28, 8]
categorization = [100, 82, 68, 55, 85, 45]

x = np.arange(len(categories))
width = 0.35

bars1 = ax.bar(x - width/2, identification, width, label='Identification',
               color=FACE_COLOR, alpha=0.8, edgecolor='black', linewidth=1.5)
bars2 = ax.bar(x + width/2, categorization, width, label='Categorization',
               color=ACCENT_COLOR, alpha=0.8, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{int(height)}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Highlight faces
ax.axvspan(-0.5, 0.5, alpha=0.15, color='yellow', zorder=0)
ax.text(0, 105, 'FACES', ha='center', fontweight='bold', fontsize=13, color='red')

ax.set_xlabel('Category', fontweight='bold', fontsize=14)
ax.set_ylabel('Accuracy (%)', fontweight='bold', fontsize=14)
ax.set_title('Population Coding Performance by Category', fontweight='bold', fontsize=16, pad=20)
ax.set_xticks(x)
ax.set_xticklabels(categories, fontweight='bold')
ax.legend(loc='upper right', fontsize=12, framealpha=0.9)
ax.set_ylim(0, 110)
ax.grid(axis='y', alpha=0.3)

# Add chance levels
ax.axhline(y=1.04, color='red', linestyle='--', linewidth=1, alpha=0.5, label='ID Chance (1.04%)')
ax.axhline(y=16.67, color='orange', linestyle='--', linewidth=1, alpha=0.5, label='Cat Chance (16.67%)')

plt.tight_layout()
plt.savefig('generated_charts/accuracy_comparison.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: accuracy_comparison.png")

# ========== Chart 2: Temporal Dynamics Timeline ==========
print("[2/6] Creating temporal dynamics chart...")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# Time data
time = np.linspace(0, 350, 100)

# Simulate categorization curve (peaks at 133ms)
cat_accuracy = 100 * (1 / (1 + np.exp(-0.08 * (time - 133))))
cat_accuracy[time < 50] = 16.67  # Chance level before 50ms

# Simulate identification curve (peaks at 192ms)
id_accuracy = 74 * (1 / (1 + np.exp(-0.06 * (time - 192))))
id_accuracy[time < 50] = 1.04  # Chance level before 50ms

# Plot categorization
ax1.plot(time, cat_accuracy, linewidth=3, color='red', label='Categorization')
ax1.axhline(y=100, color='red', linestyle='--', alpha=0.3)
ax1.axvline(x=133, color='red', linestyle=':', linewidth=2, alpha=0.7)
ax1.text(133, 105, '133 ms\n(Peak)', ha='center', fontweight='bold', fontsize=11, color='red')
ax1.axvspan(0, 200, alpha=0.1, color='gray', label='Stimulus ON')
ax1.set_ylabel('Categorization\nAccuracy (%)', fontweight='bold', fontsize=13)
ax1.set_title('Temporal Dynamics of Face Processing', fontweight='bold', fontsize=16, pad=15)
ax1.set_ylim(0, 110)
ax1.legend(loc='lower right', fontsize=11)
ax1.grid(True, alpha=0.3)

# Plot identification
ax2.plot(time, id_accuracy, linewidth=3, color=FACE_COLOR, label='Identification')
ax2.axhline(y=74, color=FACE_COLOR, linestyle='--', alpha=0.3)
ax2.axvline(x=192, color=FACE_COLOR, linestyle=':', linewidth=2, alpha=0.7)
ax2.text(192, 78, '192 ms\n(Peak)', ha='center', fontweight='bold', fontsize=11, color=FACE_COLOR)
ax2.axvspan(0, 200, alpha=0.1, color='gray')

# Highlight 59ms difference
ax2.annotate('', xy=(192, 40), xytext=(133, 40),
            arrowprops=dict(arrowstyle='<->', color=HIGHLIGHT_COLOR, lw=3))
ax2.text(162.5, 45, '59 ms\ndifference', ha='center', fontweight='bold',
         fontsize=12, color=HIGHLIGHT_COLOR, bbox=dict(boxstyle='round', facecolor='white', edgecolor=HIGHLIGHT_COLOR, linewidth=2))

ax2.set_xlabel('Time after stimulus onset (ms)', fontweight='bold', fontsize=13)
ax2.set_ylabel('Identification\nAccuracy (%)', fontweight='bold', fontsize=13)
ax2.set_ylim(0, 85)
ax2.legend(loc='lower right', fontsize=11)
ax2.grid(True, alpha=0.3)
ax2.set_xlim(0, 350)

plt.tight_layout()
plt.savefig('generated_charts/temporal_dynamics.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: temporal_dynamics.png")

# ========== Chart 3: Method Pipeline Flowchart ==========
print("[3/6] Creating method pipeline flowchart...")

fig, ax = plt.subplots(figsize=(12, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)
ax.axis('off')

# Title
ax.text(5, 11.5, 'Population Vector Analysis Pipeline', ha='center', fontsize=18, fontweight='bold')

# Step 1: Data Collection
rect1 = FancyBboxPatch((0.5, 9.5), 4, 1.2, boxstyle="round,pad=0.1",
                       facecolor=ACCENT_COLOR, edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect1)
ax.text(2.5, 10.1, 'Step 1: Data Collection', ha='center', fontsize=13, fontweight='bold', color='white')
ax.text(2.5, 9.75, 'N=94 cells, 96 images, 5 trials each', ha='center', fontsize=10, color='white')

# Arrow 1
arrow1 = FancyArrowPatch((2.5, 9.5), (2.5, 8.7),
                        arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow1)

# Step 2: Template Vector Construction
rect2 = FancyBboxPatch((0.5, 7.2), 4, 1.3, boxstyle="round,pad=0.1",
                       facecolor=FACE_COLOR, edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect2)
ax.text(2.5, 8.2, 'Step 2: Template Vectors (Training)', ha='center', fontsize=13, fontweight='bold', color='white')
ax.text(2.5, 7.85, '4 trials × 94 cells → Average', ha='center', fontsize=10, color='white')
ax.text(2.5, 7.5, '96 template vectors (94-dimensional)', ha='center', fontsize=10, color='white')

# Arrow 2
arrow2 = FancyArrowPatch((2.5, 7.2), (2.5, 6.4),
                        arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow2)

# Step 3: Test Vector Generation
rect3 = FancyBboxPatch((5.5, 7.2), 4, 1.3, boxstyle="round,pad=0.1",
                       facecolor='#9333EA', edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect3)
ax.text(7.5, 8.2, 'Step 3: Test Vectors (Testing)', ha='center', fontsize=13, fontweight='bold', color='white')
ax.text(7.5, 7.85, '1 trial (5th) × 94 cells', ha='center', fontsize=10, color='white')
ax.text(7.5, 7.5, '96 test vectors (single-trial)', ha='center', fontsize=10, color='white')

# Arrow 3
arrow3 = FancyArrowPatch((7.5, 7.2), (5, 6.4),
                        arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow3)

# Step 4: Distance Calculation
rect4 = FancyBboxPatch((0.5, 4.9), 9, 1.3, boxstyle="round,pad=0.1",
                       facecolor=SUCCESS_COLOR, edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect4)
ax.text(5, 5.9, 'Step 4: Euclidean Distance Calculation', ha='center', fontsize=13, fontweight='bold', color='white')
ax.text(5, 5.55, 'd = √[Σ(test_i - template_j)²]', ha='center', fontsize=11, color='white', family='monospace')
ax.text(5, 5.2, '96 × 96 distance matrix', ha='center', fontsize=10, color='white')

# Arrow 4
arrow4 = FancyArrowPatch((5, 4.9), (5, 4.1),
                        arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow4)

# Step 5a: Identification
rect5a = FancyBboxPatch((0.5, 2.3), 4, 1.6, boxstyle="round,pad=0.1",
                        facecolor=HIGHLIGHT_COLOR, edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect5a)
ax.text(2.5, 3.5, 'Step 5a: Identification', ha='center', fontsize=12, fontweight='bold', color='white')
ax.text(2.5, 3.1, 'Find MIN distance', ha='center', fontsize=10, color='white')
ax.text(2.5, 2.8, 'Same image? → Correct', ha='center', fontsize=10, color='white')
ax.text(2.5, 2.5, 'Result: 74% (Faces)', ha='center', fontsize=10, color='white', weight='bold')

# Step 5b: Categorization
rect5b = FancyBboxPatch((5.5, 2.3), 4, 1.6, boxstyle="round,pad=0.1",
                        facecolor='#DC2626', edgecolor='black', linewidth=2, alpha=0.7)
ax.add_patch(rect5b)
ax.text(7.5, 3.5, 'Step 5b: Categorization', ha='center', fontsize=12, fontweight='bold', color='white')
ax.text(7.5, 3.1, 'Mean distance per category', ha='center', fontsize=10, color='white')
ax.text(7.5, 2.8, 'MIN category → Correct', ha='center', fontsize=10, color='white')
ax.text(7.5, 2.5, 'Result: 100% (Faces)', ha='center', fontsize=10, color='white', weight='bold')

# Arrow split
arrow5a = FancyArrowPatch((5, 4.1), (2.5, 3.9),
                         arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow5a)
arrow5b = FancyArrowPatch((5, 4.1), (7.5, 3.9),
                         arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow5b)

# Final arrows
arrow6a = FancyArrowPatch((2.5, 2.3), (3.5, 1.2),
                         arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow6a)
arrow6b = FancyArrowPatch((7.5, 2.3), (6.5, 1.2),
                         arrowstyle='->', mutation_scale=30, linewidth=3, color='black')
ax.add_patch(arrow6b)

# Result box
rect_result = FancyBboxPatch((3, 0.3), 4, 0.7, boxstyle="round,pad=0.1",
                            facecolor='gold', edgecolor='black', linewidth=3, alpha=0.9)
ax.add_patch(rect_result)
ax.text(5, 0.65, 'Population Code Successfully Decodes Face Identity',
        ha='center', fontsize=12, fontweight='bold', color='black')

plt.tight_layout()
plt.savefig('generated_charts/method_pipeline.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: method_pipeline.png")

# ========== Chart 4: Key Statistics Summary ==========
print("[4/6] Creating key statistics summary...")

fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(5, 9.5, 'Part 1: Key Findings', ha='center', fontsize=20, fontweight='bold')

# Box 1: 97%
rect1 = Rectangle((0.5, 6.5), 2.5, 2.5, facecolor=FACE_COLOR, edgecolor='black', linewidth=3, alpha=0.8)
ax.add_patch(rect1)
ax.text(1.75, 8.3, '97%', ha='center', fontsize=48, fontweight='bold', color='white')
ax.text(1.75, 7.3, 'Face-Selective\nCells', ha='center', fontsize=14, fontweight='bold', color='white')

# Box 2: FSI
rect2 = Rectangle((3.5, 6.5), 2.5, 2.5, facecolor=ACCENT_COLOR, edgecolor='black', linewidth=3, alpha=0.8)
ax.add_patch(rect2)
ax.text(4.75, 8.3, '0.87', ha='center', fontsize=48, fontweight='bold', color='white')
ax.text(4.75, 7.3, 'Face Selectivity\nIndex (FSI)', ha='center', fontsize=14, fontweight='bold', color='white')

# Box 3: Ratio
rect3 = Rectangle((6.5, 6.5), 2.5, 2.5, facecolor=SUCCESS_COLOR, edgecolor='black', linewidth=3, alpha=0.8)
ax.add_patch(rect3)
ax.text(7.75, 8.3, '19:1', ha='center', fontsize=48, fontweight='bold', color='white')
ax.text(7.75, 7.3, 'Face:Non-face\nResponse', ha='center', fontsize=14, fontweight='bold', color='white')

# Part 2 title
ax.text(5, 5.8, 'Part 2: Research Questions', ha='center', fontsize=18, fontweight='bold')

# Question boxes
questions = [
    ("1", "Identity Discrimination?", FACE_COLOR),
    ("2", "Population Coding?", ACCENT_COLOR),
    ("3", "Temporal Dynamics?", '#9333EA')
]

y_pos = 4.5
for num, text, color in questions:
    rect = FancyBboxPatch((1, y_pos), 8, 0.8, boxstyle="round,pad=0.05",
                         facecolor=color, edgecolor='black', linewidth=2, alpha=0.7)
    ax.add_patch(rect)

    circle = Circle((1.5, y_pos + 0.4), 0.3, facecolor='white', edgecolor='black', linewidth=2)
    ax.add_patch(circle)
    ax.text(1.5, y_pos + 0.4, num, ha='center', va='center', fontsize=18, fontweight='bold', color=color)

    ax.text(2.2, y_pos + 0.4, text, va='center', fontsize=16, fontweight='bold', color='white')

    y_pos -= 1.2

plt.tight_layout()
plt.savefig('generated_charts/key_statistics.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: key_statistics.png")

# ========== Chart 5: Hypothesis Comparison ==========
print("[5/6] Creating hypothesis comparison diagram...")

fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(6, 9.5, 'Two Hypotheses for 97% Face Selectivity', ha='center', fontsize=18, fontweight='bold')

# Hypothesis A
ax.text(3, 8.5, 'Hypothesis A: Pre-Selective Input', ha='center', fontsize=14, fontweight='bold', color=FACE_COLOR)

# Boxes for Hypothesis A
rect_a1 = FancyBboxPatch((1.5, 6.8), 1.3, 0.8, boxstyle="round,pad=0.05",
                        facecolor='lightblue', edgecolor=FACE_COLOR, linewidth=2)
ax.add_patch(rect_a1)
ax.text(2.15, 7.2, 'Upstream\n(Face-Sel)', ha='center', fontsize=9, fontweight='bold')

arrow_a1 = FancyArrowPatch((2.8, 7.2), (3.5, 7.2),
                          arrowstyle='->', mutation_scale=20, linewidth=2, color=FACE_COLOR)
ax.add_patch(arrow_a1)

rect_a2 = FancyBboxPatch((3.5, 6.8), 1.3, 0.8, boxstyle="round,pad=0.05",
                        facecolor=FACE_COLOR, edgecolor='black', linewidth=2)
ax.add_patch(rect_a2)
ax.text(4.15, 7.2, 'Middle\nPatch\n97% FS', ha='center', fontsize=9, fontweight='bold', color='white')

# Hypothesis B
ax.text(9, 8.5, 'Hypothesis B: In Situ Generation', ha='center', fontsize=14, fontweight='bold', color='#9333EA')

# Boxes for Hypothesis B
rect_b1 = FancyBboxPatch((7.5, 6.8), 1.3, 0.8, boxstyle="round,pad=0.05",
                        facecolor='lightgray', edgecolor='gray', linewidth=2)
ax.add_patch(rect_b1)
ax.text(8.15, 7.2, 'Upstream\n(Mixed)', ha='center', fontsize=9, fontweight='bold')

arrow_b1 = FancyArrowPatch((8.8, 7.2), (9.5, 7.2),
                          arrowstyle='->', mutation_scale=20, linewidth=2, color='#9333EA')
ax.add_patch(arrow_b1)

rect_b2 = FancyBboxPatch((9.5, 6.8), 1.3, 0.8, boxstyle="round,pad=0.05",
                        facecolor='#9333EA', edgecolor='black', linewidth=2)
ax.add_patch(rect_b2)
ax.text(10.15, 7.2, 'Middle\nPatch\n97% FS', ha='center', fontsize=9, fontweight='bold', color='white')

# Predictions for A
ax.text(3, 6, 'Predictions:', ha='center', fontsize=12, fontweight='bold', color=FACE_COLOR)
ax.text(3, 5.5, '[OK] Hierarchical filtering', ha='center', fontsize=10)
ax.text(3, 5.1, '[OK] Gradual accumulation', ha='center', fontsize=10)
ax.text(3, 4.7, '[OK] Posterior patch input', ha='center', fontsize=10)

# Predictions for B
ax.text(9, 6, 'Predictions:', ha='center', fontsize=12, fontweight='bold', color='#9333EA')
ax.text(9, 5.5, '[OK] Single-step computation', ha='center', fontsize=10)
ax.text(9, 5.1, '[OK] Powerful local circuits', ha='center', fontsize=10)
ax.text(9, 4.7, '[OK] Special connectivity', ha='center', fontsize=10)

# Current evidence box
rect_evidence = FancyBboxPatch((3, 2), 6, 1.5, boxstyle="round,pad=0.1",
                              facecolor='gold', edgecolor='black', linewidth=3, alpha=0.3)
ax.add_patch(rect_evidence)
ax.text(6, 3.1, 'Current Evidence:', ha='center', fontsize=13, fontweight='bold')
ax.text(6, 2.7, 'Input sources not yet characterized', ha='center', fontsize=11)
ax.text(6, 2.4, 'Both hypotheses remain viable', ha='center', fontsize=11, style='italic')

plt.tight_layout()
plt.savefig('generated_charts/hypothesis_comparison.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: hypothesis_comparison.png")

# ========== Chart 6: Four Core Contributions ==========
print("[6/6] Creating core contributions summary...")

fig, ax = plt.subplots(figsize=(12, 10))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis('off')

# Title
ax.text(6, 9.5, 'Core Contributions of Part 2', ha='center', fontsize=20, fontweight='bold')

contributions = [
    {
        'num': '1',
        'title': 'Detection → Recognition',
        'desc': '74% ID accuracy (71× above chance)',
        'color': FACE_COLOR,
        'pos': (0.5, 6.5)
    },
    {
        'num': '2',
        'title': 'Population Coding',
        'desc': '94 cells → 100% categorization',
        'color': ACCENT_COLOR,
        'pos': (6.5, 6.5)
    },
    {
        'num': '3',
        'title': 'Temporal Hierarchy',
        'desc': 'Category (133ms) → Identity (192ms)',
        'color': '#9333EA',
        'pos': (0.5, 3)
    },
    {
        'num': '4',
        'title': 'Dedicated Module',
        'desc': 'First single-form-selective region',
        'color': SUCCESS_COLOR,
        'pos': (6.5, 3)
    }
]

for contrib in contributions:
    x, y = contrib['pos']

    # Main box
    rect = FancyBboxPatch((x, y), 5, 2.5, boxstyle="round,pad=0.15",
                         facecolor=contrib['color'], edgecolor='black', linewidth=3, alpha=0.8)
    ax.add_patch(rect)

    # Number circle
    circle = Circle((x + 0.6, y + 2), 0.45, facecolor='white', edgecolor='black', linewidth=2.5)
    ax.add_patch(circle)
    ax.text(x + 0.6, y + 2, contrib['num'], ha='center', va='center',
            fontsize=28, fontweight='bold', color=contrib['color'])

    # Title
    ax.text(x + 2.5, y + 1.9, contrib['title'], ha='center', va='center',
            fontsize=16, fontweight='bold', color='white')

    # Description
    ax.text(x + 2.5, y + 1.2, contrib['desc'], ha='center', va='center',
            fontsize=12, color='white', style='italic')

# Take-home message
rect_msg = FancyBboxPatch((1, 0.5), 10, 1.5, boxstyle="round,pad=0.15",
                         facecolor='gold', edgecolor='black', linewidth=4, alpha=0.9)
ax.add_patch(rect_msg)
ax.text(6, 1.6, 'Take-Home Message:', ha='center', fontsize=14, fontweight='bold')
ax.text(6, 1.1, 'Population coding in middle face patch supports fine-grained identity', ha='center', fontsize=12)
ax.text(6, 0.75, 'discrimination with ~60ms temporal hierarchy (category → identity)', ha='center', fontsize=12)

plt.tight_layout()
plt.savefig('generated_charts/core_contributions.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()
print("   [OK] Saved: core_contributions.png")

print("\n" + "=" * 60)
print("All visualization charts created successfully!")
print("Output directory: generated_charts/")
print("=" * 60)
