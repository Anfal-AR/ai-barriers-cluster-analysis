"""
Frequency and Distribution Charts
=================================
Creates bar charts for AI adoption rates and barrier prevalence distributions.

Author: Anfal Rababah
Study: Hierarchical Cluster Analysis of AI Implementation Constraints in Education
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context("paper", font_scale=1.1)

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 12))

# ============================================
# Plot 1: AI Usage Frequency Distribution
# ============================================
ax1 = axes[0, 0]

frequency_data = pd.DataFrame({
    'Category': ['Never', 'Rarely', 'Monthly', 'Weekly', 'Daily'],
    'Percentage': [15.3, 19.6, 22.2, 26.5, 15.3],
    'n': [29, 37, 42, 50, 29]
})

colors = ['#E74C3C', '#F39C12', '#F1C40F', '#2ECC71', '#27AE60']
bars = ax1.bar(frequency_data['Category'], frequency_data['Percentage'], 
               color=colors, edgecolor='white', linewidth=1.5)

# Add value labels
for bar, n in zip(bars, frequency_data['n']):
    height = bar.get_height()
    ax1.annotate(f'{height}%\n(n={n})', 
                xy=(bar.get_x() + bar.get_width()/2, height),
                ha='center', va='bottom', fontsize=10, fontweight='bold')

ax1.set_ylabel('Percentage of Educators', fontsize=12)
ax1.set_xlabel('AI Usage Frequency', fontsize=12)
ax1.set_title('A) Distribution of AI Integration Frequency (N=189)', 
              fontsize=13, fontweight='bold', pad=10)
ax1.set_ylim(0, 35)
ax1.axhline(y=84.7/5, color='gray', linestyle='--', alpha=0.5, label='Average if uniform')

# ============================================
# Plot 2: AI Adoption by Teaching Subject
# ============================================
ax2 = axes[0, 1]

subject_data = pd.DataFrame({
    'Subject': ['Non-Scientific', 'Scientific'],
    'Adoption': [80.8, 92.2],
    'Non-Adoption': [19.2, 7.8]
})

x = np.arange(len(subject_data['Subject']))
width = 0.6

bars_adopt = ax2.bar(x, subject_data['Adoption'], width, 
                     label='AI Adopters', color='#3498DB', edgecolor='white')
bars_non = ax2.bar(x, subject_data['Non-Adoption'], width, 
                   bottom=subject_data['Adoption'], label='Non-Adopters', 
                   color='#BDC3C7', edgecolor='white')

ax2.set_ylabel('Percentage', fontsize=12)
ax2.set_xlabel('Teaching Subject', fontsize=12)
ax2.set_title('B) AI Adoption by Teaching Subject*', fontsize=13, fontweight='bold', pad=10)
ax2.set_xticks(x)
ax2.set_xticklabels(subject_data['Subject'])
ax2.legend(loc='upper right')
ax2.set_ylim(0, 105)

# Add significance annotation
ax2.annotate('*χ²=4.22, p=.040, φ=.15', xy=(0.5, 100), ha='center', fontsize=10, style='italic')

# Add percentage labels
for i, (adopt, non) in enumerate(zip(subject_data['Adoption'], subject_data['Non-Adoption'])):
    ax2.annotate(f'{adopt}%', xy=(i, adopt/2), ha='center', va='center', 
                fontsize=11, fontweight='bold', color='white')

# ============================================
# Plot 3: Barrier Prevalence
# ============================================
ax3 = axes[1, 0]

barrier_data = pd.DataFrame({
    'Barrier': ['Skill\nDeficits', 'Cost\nBarriers', 'Technical\nAvailability', 'Language\nBarriers'],
    'Prevalence': [36.5, 27.5, 22.8, 7.9],
    'Color': ['#E74C3C', '#3498DB', '#F39C12', '#9B59B6']
})

bars = ax3.barh(barrier_data['Barrier'], barrier_data['Prevalence'], 
                color=barrier_data['Color'], edgecolor='white', height=0.6)

# Add value labels
for bar in bars:
    width = bar.get_width()
    ax3.annotate(f'{width}%', xy=(width + 1, bar.get_y() + bar.get_height()/2),
                va='center', fontsize=11, fontweight='bold')

ax3.set_xlabel('Percentage of Educators Reporting Barrier', fontsize=12)
ax3.set_title('C) Prevalence of Implementation Constraints (N=189)', 
              fontsize=13, fontweight='bold', pad=10)
ax3.set_xlim(0, 45)

# Add 78.3% annotation
ax3.text(40, -0.5, '78.3% reported\nat least one barrier', 
         fontsize=10, style='italic', ha='right')

# ============================================
# Plot 4: Cluster Distribution
# ============================================
ax4 = axes[1, 1]

cluster_data = pd.DataFrame({
    'Cluster': ['Minimal\nConstraints', 'Cost-\nDominant', 'Availability-\nDominant', 
                'Language-\nConstrained', 'Multiple\nConstraints'],
    'Percentage': [51.3, 20.1, 16.4, 3.7, 8.5],
    'n': [97, 38, 31, 7, 16],
    'Color': ['#2ECC71', '#3498DB', '#F39C12', '#9B59B6', '#E74C3C']
})

# Pie chart
wedges, texts, autotexts = ax4.pie(
    cluster_data['Percentage'], 
    labels=cluster_data['Cluster'],
    autopct=lambda pct: f'{pct:.1f}%' if pct > 5 else '',
    colors=cluster_data['Color'],
    explode=[0.02, 0.02, 0.02, 0.05, 0.02],
    startangle=90,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2}
)

# Style adjustments
for autotext in autotexts:
    autotext.set_fontsize(10)
    autotext.set_fontweight('bold')

ax4.set_title('D) Educator Cluster Distribution (8 clusters collapsed to 5)', 
              fontsize=13, fontweight='bold', pad=10)

# Add model fit annotation
ax4.text(0, -1.3, 'Model Fit: R²=0.778, Silhouette=0.650', 
         fontsize=10, style='italic', ha='center', transform=ax4.transAxes)

# Adjust layout
plt.tight_layout()

# Save
plt.savefig('frequency_charts.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.savefig('frequency_charts.svg', bbox_inches='tight', facecolor='white')

print("Saved: frequency_charts.png, frequency_charts.svg")
plt.show()
