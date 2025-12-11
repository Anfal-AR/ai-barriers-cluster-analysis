"""
Cluster Profile Heatmap Visualization
=====================================
Creates a heatmap showing standardized barrier scores (z-scores) across 8 educator clusters.

Author: Anfal Rababah
Study: Hierarchical Cluster Analysis of AI Implementation Constraints in Education
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context("paper", font_scale=1.2)

# Cluster data from JASP hierarchical clustering output
cluster_data = pd.DataFrame({
    'Cluster': ['1\n(n=97)', '2\n(n=38)', '3\n(n=7)', '4\n(n=8)', 
                '5\n(n=4)', '6\n(n=2)', '7\n(n=31)', '8\n(n=2)'],
    'Cost': [-0.61, 1.62, -0.61, 1.62, 1.62, 1.62, -0.61, -0.61],
    'Availability': [-0.54, -0.54, -0.54, 1.84, -0.54, 1.84, 1.84, 1.84],
    'Skill': [0.27, -0.48, 0.43, -0.24, -0.24, 0.28, -0.29, 0.28],
    'Language': [-0.29, -0.29, 3.40, -0.29, 3.40, 3.40, -0.29, 3.40]
})

# Profile labels
profile_labels = [
    'Minimal\nConstraints',
    'Cost-\nDominant',
    'Language-\nConstrained',
    'Cost +\nAvailability',
    'Cost +\nLanguage',
    'Multiple\nConstraints',
    'Availability-\nDominant',
    'Availability +\nLanguage'
]

# Create figure
fig, ax = plt.subplots(figsize=(12, 8))

# Prepare data for heatmap (transpose for better visualization)
heatmap_data = cluster_data.set_index('Cluster')[['Cost', 'Availability', 'Skill', 'Language']].T

# Create heatmap
cmap = sns.diverging_palette(240, 10, as_cmap=True)  # Blue (low) to Red (high)
hm = sns.heatmap(
    heatmap_data, 
    annot=True, 
    fmt='.2f',
    cmap=cmap,
    center=0,
    vmin=-1.5,
    vmax=3.5,
    linewidths=0.5,
    cbar_kws={'label': 'Standardized Score (z)', 'shrink': 0.8},
    ax=ax
)

# Customize
ax.set_title('Cluster Constraint Profiles (z-scores)\nRed = High Prevalence, Blue = Low Prevalence', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xlabel('Cluster (with sample size)', fontsize=12)
ax.set_ylabel('Barrier Type', fontsize=12)

# Add profile labels as second x-axis
ax2 = ax.twiny()
ax2.set_xlim(ax.get_xlim())
ax2.set_xticks([i + 0.5 for i in range(8)])
ax2.set_xticklabels(profile_labels, fontsize=9, ha='center')
ax2.tick_params(length=0)

# Adjust layout
plt.tight_layout()

# Save figure
plt.savefig('cluster_profiles_heatmap.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig('cluster_profiles_heatmap.svg', bbox_inches='tight', facecolor='white')

print("Saved: cluster_profiles_heatmap.png, cluster_profiles_heatmap.svg")
plt.show()
