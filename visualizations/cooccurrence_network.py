"""
Co-occurrence Network Visualization
====================================
Creates a network diagram showing relationships between implementation barriers.
Node size represents prevalence, edge color/style represents association strength.

Author: Anfal Rababah
Study: Hierarchical Cluster Analysis of AI Implementation Constraints in Education
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-whitegrid')

# Barrier data
barriers = {
    'Cost': {'prevalence': 27.5, 'pos': (0.8, 0.3)},
    'Availability': {'prevalence': 22.8, 'pos': (0.2, 0.3)},
    'Skill': {'prevalence': 36.5, 'pos': (0.5, 0.8)},
    'Language': {'prevalence': 7.9, 'pos': (0.5, 0.1)}
}

# Co-occurrence relationships (phi coefficients)
relationships = [
    ('Cost', 'Skill', -0.246, '<.001'),      # Significant negative
    ('Availability', 'Skill', -0.123, '.090'), # Near-significant negative
    ('Cost', 'Availability', -0.052, '.477'),
    ('Cost', 'Language', 0.082, '.259'),
    ('Availability', 'Language', 0.027, '.704'),
    ('Skill', 'Language', 0.067, '.394')
]

# Create figure
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(-0.1, 1.1)
ax.set_ylim(-0.1, 1.1)
ax.set_aspect('equal')
ax.axis('off')

# Draw edges first (behind nodes)
for b1, b2, phi, p in relationships:
    x1, y1 = barriers[b1]['pos']
    x2, y2 = barriers[b2]['pos']
    
    # Determine edge style based on significance
    if p == '<.001':
        color = '#E74C3C'  # Red - significant
        linewidth = 3
        linestyle = '-'
        label = f'φ={phi:.3f}***'
    elif p == '.090':
        color = '#F39C12'  # Orange - near-significant
        linewidth = 2
        linestyle = '--'
        label = f'φ={phi:.3f}†'
    else:
        color = '#BDC3C7'  # Gray - non-significant
        linewidth = 1
        linestyle = ':'
        label = None
    
    # Draw edge
    ax.plot([x1, x2], [y1, y2], color=color, linewidth=linewidth, 
            linestyle=linestyle, zorder=1, alpha=0.8)
    
    # Add phi label for significant/near-significant edges
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        # Offset label slightly
        offset_x = 0.08 if b1 == 'Cost' and b2 == 'Skill' else 0.05
        offset_y = 0.03 if b1 == 'Availability' and b2 == 'Skill' else 0
        ax.annotate(label, (mid_x + offset_x, mid_y + offset_y), 
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                            edgecolor=color, alpha=0.9))

# Draw nodes
for name, data in barriers.items():
    x, y = data['pos']
    # Node size proportional to prevalence
    size = data['prevalence'] * 50
    
    # Color based on prevalence
    if data['prevalence'] > 30:
        color = '#3498DB'  # Blue - high prevalence
    elif data['prevalence'] > 20:
        color = '#2ECC71'  # Green - moderate
    else:
        color = '#9B59B6'  # Purple - low
    
    # Draw node
    circle = plt.Circle((x, y), size/500, color=color, ec='white', 
                        linewidth=2, zorder=2, alpha=0.9)
    ax.add_patch(circle)
    
    # Add label
    ax.annotate(f'{name}\n({data["prevalence"]}%)', (x, y), 
               ha='center', va='center', fontsize=11, fontweight='bold',
               color='white', zorder=3)

# Title
ax.set_title('Co-occurrence Network of Implementation Constraints\n', 
             fontsize=14, fontweight='bold')

# Legend
legend_elements = [
    mpatches.Patch(facecolor='#E74C3C', label='Significant (p<.001)'),
    mpatches.Patch(facecolor='#F39C12', label='Near-significant (p=.090)'),
    mpatches.Patch(facecolor='#BDC3C7', label='Non-significant'),
]
ax.legend(handles=legend_elements, loc='upper left', frameon=True, 
         fontsize=10, title='Edge Type', title_fontsize=11)

# Add note
ax.text(0.5, -0.05, 
        'Note: Node size ∝ barrier prevalence. Negative φ indicates barriers tend NOT to co-occur.',
        ha='center', fontsize=9, style='italic', transform=ax.transAxes)

# Save
plt.tight_layout()
plt.savefig('cooccurrence_network.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig('cooccurrence_network.svg', bbox_inches='tight', facecolor='white')

print("Saved: cooccurrence_network.png, cooccurrence_network.svg")
plt.show()
