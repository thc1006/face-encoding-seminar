# -*- coding: utf-8 -*-
"""
Enhanced Visualization Generator v2.0
Creates improved charts with:
- Color encoding
- Simplified text
- Visual annotations
- Icons and symbols
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
import numpy as np
import sys
import io

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Global color scheme for semantic encoding
COLOR_SCHEME = {
    'face': '#1E3A8A',        # Deep blue - face-related
    'non_face': '#6B7280',    # Gray - non-face
    'significant': '#EF4444', # Red - statistical significance
    'highlight': '#F59E0B',   # Gold - key findings
    'temporal': '#F97316',    # Orange - temporal dynamics
    'hyp_a': '#9333EA',       # Purple - Hypothesis A
    'hyp_b': '#10B981',       # Green - Hypothesis B
    'background': '#F3F4F6',  # Light gray background
    'text': '#1F2937'         # Dark gray text
}

def create_annotated_fig3a():
    """Create annotated version of Fig3A with visual guides"""
    print("Creating annotated Fig3A...")

    # Load original image
    from PIL import Image
    try:
        img = Image.open('../assets/images/Fig3A.png')
    except:
        print("Warning: Fig3A.png not found, creating placeholder")
        # Create a placeholder correlation matrix
        np.random.seed(42)
        n = 16
        # Create block diagonal structure
        corr_matrix = np.random.rand(n, n) * 0.3
        for i in range(n):
            corr_matrix[i, i] = 1.0  # Diagonal
            # Add some structure
            if i < n//2:
                corr_matrix[i, :n//2] += 0.4
            else:
                corr_matrix[i, n//2:] += 0.4

        fig, ax = plt.subplots(figsize=(12, 12))
        im = ax.imshow(corr_matrix, cmap='RdYlBu_r', vmin=0, vmax=1)

        # Add grid
        ax.set_xticks(np.arange(n))
        ax.set_yticks(np.arange(n))
        ax.grid(False)

        # Labels
        ax.set_xlabel('Test Face', fontsize=14, weight='bold')
        ax.set_ylabel('Template Face', fontsize=14, weight='bold')

        # Add colorbar
        cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_label('Correlation', fontsize=12)
    else:
        fig, ax = plt.subplots(figsize=(12, 12))
        ax.imshow(img)
        ax.axis('off')

    # Overlay annotations

    # 1. Red diagonal line (perfect accuracy)
    ax.plot([50, 950], [50, 950], 'r--', linewidth=4, label='Perfect accuracy', alpha=0.8)

    # 2. Green box around face block (assuming 16x16 grid, faces in upper-left)
    rect_size = 500  # Adjust based on actual image
    rect = Rectangle((30, 30), rect_size, rect_size,
                     linewidth=4, edgecolor='#10B981', facecolor='none',
                     linestyle='--', alpha=0.9)
    ax.add_patch(rect)

    # 3. Arrow annotation
    ax.annotate('Same face\n= high correlation',
                xy=(250, 250), xytext=(600, 150),
                fontsize=16, weight='bold',
                color=COLOR_SCHEME['highlight'],
                bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor=COLOR_SCHEME['highlight'], linewidth=2),
                arrowprops=dict(arrowstyle='->', lw=3, color=COLOR_SCHEME['highlight']))

    # 4. Label for face block
    ax.text(rect_size//2 + 30, -20, 'Face Identity Block',
            fontsize=14, weight='bold', color='#10B981',
            ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/Fig3A_annotated.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] Fig3A_annotated.png saved")


def create_improved_method_pipeline():
    """Create improved method pipeline with icons and simplified text"""
    print("Creating improved method pipeline...")

    fig, ax = plt.subplots(figsize=(14, 12))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Define steps with simplified text
    steps = [
        {
            'icon': '1',  # Step number as icon
            'title': 'Data Collection',
            'text': '94 cells, 44 faces x 21-25 trials',
            'y': 10,
            'color': '#DBEAFE'
        },
        {
            'icon': '2',
            'title': 'Template Construction',
            'text': 'Average responses per face',
            'y': 8,
            'color': '#E0E7FF'
        },
        {
            'icon': '3',
            'title': 'Test Phase',
            'text': 'Single-trial population vectors',
            'y': 6,
            'color': '#FCE7F3'
        },
        {
            'icon': '4',
            'title': 'Distance Calculation',
            'text': 'Correlation to all templates',
            'y': 4,
            'color': '#FEF3C7'
        },
        {
            'icon': '5',
            'title': 'Decode Identity',
            'text': 'Smallest distance = identity',
            'y': 2,
            'color': '#D1FAE5'
        }
    ]

    # Draw steps
    for i, step in enumerate(steps):
        # Box
        box = FancyBboxPatch((1, step['y']-0.3), 8, 1.2,
                            boxstyle="round,pad=0.1",
                            facecolor=step['color'],
                            edgecolor=COLOR_SCHEME['face'],
                            linewidth=3)
        ax.add_patch(box)

        # Icon circle
        circle = Circle((1.7, step['y']+0.3), 0.35,
                       facecolor=COLOR_SCHEME['face'],
                       edgecolor='white',
                       linewidth=2)
        ax.add_patch(circle)

        # Step number
        ax.text(1.7, step['y']+0.3, step['icon'],
               fontsize=20, weight='bold', color='white',
               ha='center', va='center')

        # Title
        ax.text(2.5, step['y']+0.5, step['title'],
               fontsize=18, weight='bold', color=COLOR_SCHEME['text'])

        # Description
        ax.text(2.5, step['y']+0.05, step['text'],
               fontsize=14, color=COLOR_SCHEME['text'], style='italic')

        # Arrow to next step
        if i < len(steps) - 1:
            arrow = FancyArrowPatch((5, step['y']-0.4), (5, steps[i+1]['y']+0.9),
                                   arrowstyle='->', mutation_scale=30,
                                   linewidth=3, color=COLOR_SCHEME['face'])
            ax.add_patch(arrow)

    # Bottom conclusion box
    conclusion_box = FancyBboxPatch((0.5, 0.2), 9, 0.8,
                                   boxstyle="round,pad=0.1",
                                   facecolor=COLOR_SCHEME['highlight'],
                                   edgecolor=COLOR_SCHEME['text'],
                                   linewidth=3)
    ax.add_patch(conclusion_box)

    ax.text(5, 0.6, 'Decode face identity and category from population code',
           fontsize=16, weight='bold', color='white',
           ha='center', va='center')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/method_pipeline_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] method_pipeline_v2.png saved")


def create_improved_accuracy_comparison():
    """Create improved accuracy comparison with color encoding"""
    print("Creating improved accuracy comparison...")

    fig, ax = plt.subplots(figsize=(10, 6))

    categories = ['Faces', 'Objects', 'Scrambled']
    identification = [74, 38, 12]  # Example values
    categorization = [100, 55, 45]  # Example values

    x = np.arange(len(categories))
    width = 0.35

    # Apply color scheme: face vs non-face
    colors_id = [COLOR_SCHEME['face'], COLOR_SCHEME['non_face'], COLOR_SCHEME['non_face']]
    colors_cat = [COLOR_SCHEME['face'], COLOR_SCHEME['non_face'], COLOR_SCHEME['non_face']]

    bars1 = ax.bar(x - width/2, identification, width, label='Identification',
                   color=colors_id, alpha=0.8, edgecolor='black', linewidth=1.5)
    bars2 = ax.bar(x + width/2, categorization, width, label='Categorization',
                   color=colors_cat, alpha=0.5, edgecolor='black', linewidth=1.5)

    # Highlight Faces category with yellow box
    highlight = Rectangle((x[0]-width/2-0.1, 0), width*2+0.2, 105,
                          facecolor=COLOR_SCHEME['highlight'], alpha=0.15,
                          edgecolor=COLOR_SCHEME['highlight'], linewidth=2, linestyle='--')
    ax.add_patch(highlight)

    # Add value labels on bars
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}%',
                   ha='center', va='bottom', fontsize=14, weight='bold')

    # Arrow pointing to Faces
    ax.annotate('71x above chance',
                xy=(x[0], 80), xytext=(x[0]+0.8, 95),
                fontsize=12, weight='bold',
                color=COLOR_SCHEME['significant'],
                arrowprops=dict(arrowstyle='->', lw=2, color=COLOR_SCHEME['significant']))

    ax.set_ylabel('Accuracy (%)', fontsize=14, weight='bold')
    ax.set_xlabel('Stimulus Category', fontsize=14, weight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=12)
    ax.set_ylim(0, 110)
    ax.legend(fontsize=12, loc='upper right')
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_facecolor('#FAFAFA')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/accuracy_comparison_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] accuracy_comparison_v2.png saved")


def create_improved_temporal_dynamics():
    """Create improved temporal dynamics with color-coded curves"""
    print("Creating improved temporal dynamics...")

    fig, ax = plt.subplots(figsize=(12, 6))

    # Time course data
    time = np.linspace(0, 400, 100)

    # Categorization peaks earlier
    cat_response = 30 * np.exp(-((time - 133)**2) / (2 * 40**2))

    # Identification peaks later
    id_response = 25 * np.exp(-((time - 192)**2) / (2 * 40**2))

    # Plot with semantic colors
    ax.plot(time, cat_response, linewidth=4,
           color=COLOR_SCHEME['significant'], label='Categorization', alpha=0.8)
    ax.plot(time, id_response, linewidth=4,
           color=COLOR_SCHEME['face'], label='Identification', alpha=0.8)

    # Mark peaks
    ax.plot(133, 30, 'o', markersize=15, color=COLOR_SCHEME['significant'],
           markeredgecolor='white', markeredgewidth=2)
    ax.plot(192, 25, 'o', markersize=15, color=COLOR_SCHEME['face'],
           markeredgecolor='white', markeredgewidth=2)

    # Add time labels
    ax.text(133, 32, '133 ms', ha='center', va='bottom',
           fontsize=14, weight='bold', color=COLOR_SCHEME['significant'])
    ax.text(192, 27, '192 ms', ha='center', va='bottom',
           fontsize=14, weight='bold', color=COLOR_SCHEME['face'])

    # Double arrow showing difference
    ax.annotate('', xy=(192, 20), xytext=(133, 20),
               arrowprops=dict(arrowstyle='<->', lw=3, color=COLOR_SCHEME['temporal']))
    ax.text(162.5, 21, '59 ms', ha='center', va='bottom',
           fontsize=16, weight='bold', color=COLOR_SCHEME['temporal'],
           bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor=COLOR_SCHEME['temporal'], linewidth=2))

    ax.set_xlabel('Time (ms)', fontsize=14, weight='bold')
    ax.set_ylabel('Response Strength (a.u.)', fontsize=14, weight='bold')
    ax.set_xlim(0, 400)
    ax.set_ylim(0, 35)
    ax.legend(fontsize=13, loc='upper right', framealpha=0.9)
    ax.grid(alpha=0.3, linestyle='--')
    ax.set_facecolor('#FAFAFA')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/temporal_dynamics_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] temporal_dynamics_v2.png saved")


def create_improved_hypothesis_comparison():
    """Create improved hypothesis comparison with color encoding"""
    print("Creating improved hypothesis comparison...")

    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Hypothesis A (left) - Purple
    box_a = FancyBboxPatch((0.3, 3), 4, 6,
                          boxstyle="round,pad=0.2",
                          facecolor='#F3E8FF',
                          edgecolor=COLOR_SCHEME['hyp_a'],
                          linewidth=4)
    ax.add_patch(box_a)

    # Hypothesis A title
    ax.text(2.3, 8.5, 'Hypothesis A', fontsize=20, weight='bold',
           color=COLOR_SCHEME['hyp_a'], ha='center')

    ax.text(2.3, 7.8, 'Pre-selective Input', fontsize=16,
           color=COLOR_SCHEME['hyp_a'], ha='center', style='italic')

    # Hypothesis A content
    ax.text(2.3, 6.5, 'Non-selective inputs', fontsize=14, ha='center')
    ax.text(2.3, 6.0, '↓', fontsize=20, ha='center')
    ax.text(2.3, 5.5, 'Mixed selectivity', fontsize=14, ha='center')

    # Predictions with X mark
    ax.text(2.3, 4.5, 'Predicts:', fontsize=13, weight='bold', ha='center')
    ax.text(2.3, 4.0, '• Strong non-face responses', fontsize=12, ha='center')
    ax.text(2.3, 3.6, '• Poor face clustering', fontsize=12, ha='center')

    # Big X mark
    ax.text(2.3, 3.2, 'X', fontsize=50, weight='bold',
           color=COLOR_SCHEME['significant'], ha='center', alpha=0.3)

    # Hypothesis B (right) - Green
    box_b = FancyBboxPatch((5.7, 3), 4, 6,
                          boxstyle="round,pad=0.2",
                          facecolor='#ECFDF5',
                          edgecolor=COLOR_SCHEME['hyp_b'],
                          linewidth=4)
    ax.add_patch(box_b)

    # Hypothesis B title
    ax.text(7.7, 8.5, 'Hypothesis B', fontsize=20, weight='bold',
           color=COLOR_SCHEME['hyp_b'], ha='center')

    ax.text(7.7, 7.8, 'In Situ Generation', fontsize=16,
           color=COLOR_SCHEME['hyp_b'], ha='center', style='italic')

    # Hypothesis B content
    ax.text(7.7, 6.5, 'Face-selective inputs', fontsize=14, ha='center')
    ax.text(7.7, 6.0, '↓', fontsize=20, ha='center')
    ax.text(7.7, 5.5, 'In situ tuning', fontsize=14, ha='center')

    # Predictions with checkmark
    ax.text(7.7, 4.5, 'Predicts:', fontsize=13, weight='bold', ha='center')
    ax.text(7.7, 4.0, '• Weak non-face responses', fontsize=12, ha='center')
    ax.text(7.7, 3.6, '• Good face clustering', fontsize=12, ha='center')

    # Big checkmark
    ax.text(7.7, 3.2, '✓', fontsize=50, weight='bold',
           color=COLOR_SCHEME['hyp_b'], ha='center')

    # Bottom conclusion
    conclusion_box = FancyBboxPatch((1.5, 0.5), 7, 1.5,
                                   boxstyle="round,pad=0.2",
                                   facecolor=COLOR_SCHEME['highlight'],
                                   edgecolor=COLOR_SCHEME['text'],
                                   linewidth=3)
    ax.add_patch(conclusion_box)

    ax.text(5, 1.5, 'Our Data Supports Hypothesis B', fontsize=18, weight='bold',
           color='white', ha='center', va='center')
    ax.text(5, 0.9, 'Face-selective inputs generate mixed selectivity in situ', fontsize=14,
           color='white', ha='center', va='center', style='italic')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/hypothesis_comparison_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] hypothesis_comparison_v2.png saved")


def create_improved_key_statistics():
    """Create improved key statistics - split into top and bottom halves"""
    print("Creating improved key statistics (split version)...")

    # Create TOP half - Part 1 findings
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Title
    ax.text(5, 4.5, 'Part 1: Key Findings', fontsize=20, weight='bold',
           ha='center', color=COLOR_SCHEME['text'])

    # Three stat boxes
    stats = [
        {'value': '97%', 'label': 'Face-Selective\nCells', 'x': 1.5, 'color': COLOR_SCHEME['face']},
        {'value': '0.87', 'label': 'Face Selectivity\nIndex (FSI)', 'x': 5.0, 'color': COLOR_SCHEME['highlight']},
        {'value': '19:1', 'label': 'Face/Non-Face\nRatio', 'x': 8.5, 'color': COLOR_SCHEME['significant']}
    ]

    for stat in stats:
        # Box
        box = FancyBboxPatch((stat['x']-0.8, 1.2), 1.6, 2.2,
                            boxstyle="round,pad=0.15",
                            facecolor='white',
                            edgecolor=stat['color'],
                            linewidth=4)
        ax.add_patch(box)

        # Value
        ax.text(stat['x'], 2.8, stat['value'], fontsize=36, weight='bold',
               ha='center', va='center', color=stat['color'])

        # Label
        ax.text(stat['x'], 1.7, stat['label'], fontsize=11,
               ha='center', va='center', color=COLOR_SCHEME['text'])

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/key_statistics_top.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] key_statistics_top.png saved (Part 1 findings)")

    # Create BOTTOM half - Part 2 questions
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # Title
    ax.text(5, 5.5, 'Part 2: Research Questions', fontsize=20, weight='bold',
           ha='center', color=COLOR_SCHEME['text'])

    # Three questions with numbered circles
    questions = [
        {'num': '1', 'text': 'Can we decode face identity\nfrom population code?', 'y': 3.5},
        {'num': '2', 'text': 'What is the time course of\ncategory vs. identity coding?', 'y': 2.0},
        {'num': '3', 'text': 'Does face-selectivity matter\nfor identity coding?', 'y': 0.5}
    ]

    for q in questions:
        # Circle
        circle = Circle((1.5, q['y']+0.3), 0.3,
                       facecolor=COLOR_SCHEME['face'],
                       edgecolor='white',
                       linewidth=3)
        ax.add_patch(circle)

        # Number
        ax.text(1.5, q['y']+0.3, q['num'], fontsize=18, weight='bold',
               color='white', ha='center', va='center')

        # Question text
        ax.text(2.2, q['y']+0.3, q['text'], fontsize=14,
               ha='left', va='center', color=COLOR_SCHEME['text'])

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/key_statistics_bottom.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] key_statistics_bottom.png saved (Part 2 questions)")


def create_improved_core_contributions():
    """Create improved core contributions"""
    print("Creating improved core contributions...")

    fig, ax = plt.subplots(figsize=(12, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(5, 9.5, 'Four Key Findings', fontsize=24, weight='bold',
           ha='center', color=COLOR_SCHEME['text'])

    # Four contributions
    contributions = [
        {
            'num': '1',
            'title': 'Population Coding',
            'text': '74% accuracy from 94 cells\n(71x above chance)',
            'y': 7.5,
            'color': COLOR_SCHEME['face']
        },
        {
            'num': '2',
            'title': 'Temporal Dynamics',
            'text': 'Category precedes identity\nby 59ms',
            'y': 5.5,
            'color': COLOR_SCHEME['temporal']
        },
        {
            'num': '3',
            'title': 'Face-Selectivity',
            'text': 'Pure face-selective area\nsufficient for identity',
            'y': 3.5,
            'color': COLOR_SCHEME['highlight']
        },
        {
            'num': '4',
            'title': 'Mechanism',
            'text': 'In situ generation of\nmixed selectivity',
            'y': 1.5,
            'color': COLOR_SCHEME['hyp_b']
        }
    ]

    for contrib in contributions:
        # Box
        box = FancyBboxPatch((1, contrib['y']-0.4), 8, 1.3,
                            boxstyle="round,pad=0.15",
                            facecolor='white',
                            edgecolor=contrib['color'],
                            linewidth=3)
        ax.add_patch(box)

        # Number circle
        circle = Circle((1.7, contrib['y']+0.25), 0.35,
                       facecolor=contrib['color'],
                       edgecolor='white',
                       linewidth=2)
        ax.add_patch(circle)

        ax.text(1.7, contrib['y']+0.25, contrib['num'], fontsize=20, weight='bold',
               color='white', ha='center', va='center')

        # Title
        ax.text(2.5, contrib['y']+0.5, contrib['title'], fontsize=16, weight='bold',
               color=contrib['color'], va='top')

        # Description
        ax.text(2.5, contrib['y']+0.0, contrib['text'], fontsize=13,
               color=COLOR_SCHEME['text'], va='top')

    # Take-home message
    takehome_box = FancyBboxPatch((0.5, -0.3), 9, 0.8,
                                 boxstyle="round,pad=0.15",
                                 facecolor=COLOR_SCHEME['highlight'],
                                 edgecolor=COLOR_SCHEME['text'],
                                 linewidth=3)
    ax.add_patch(takehome_box)

    ax.text(5, 0.1, 'Face detection → recognition in ~60ms via dedicated neural populations',
           fontsize=15, weight='bold', color='white', ha='center', va='center')

    plt.tight_layout()
    plt.savefig('../assets/charts/v2/core_contributions_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("[OK] core_contributions_v2.png saved")


def main():
    """Generate all improved visualizations"""
    import os

    # Create output directory
    os.makedirs('../assets/charts/v2', exist_ok=True)

    print("\n" + "="*60)
    print("ENHANCED VISUALIZATION GENERATOR v2.0")
    print("="*60 + "\n")

    try:
        create_annotated_fig3a()
        create_improved_method_pipeline()
        create_improved_accuracy_comparison()
        create_improved_temporal_dynamics()
        create_improved_hypothesis_comparison()
        create_improved_key_statistics()
        create_improved_core_contributions()

        print("\n" + "="*60)
        print("SUCCESS: All enhanced visualizations generated!")
        print("="*60 + "\n")
        print("Generated files:")
        print("  - Fig3A_annotated.png (with visual guides)")
        print("  - method_pipeline_v2.png (simplified with icons)")
        print("  - accuracy_comparison_v2.png (color-coded)")
        print("  - temporal_dynamics_v2.png (color-coded curves)")
        print("  - hypothesis_comparison_v2.png (color-coded hypotheses)")
        print("  - key_statistics_top.png (Part 1 findings)")
        print("  - key_statistics_bottom.png (Part 2 questions)")
        print("  - core_contributions_v2.png (improved layout)")
        print("\nAll charts use semantic color encoding!")

    except Exception as e:
        print(f"\n[ERROR] Failed to generate visualizations: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
