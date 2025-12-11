# JASP Analysis Workflow

## Overview

All statistical analyses for this study were conducted in JASP (v0.19.3.0). This document provides a step-by-step guide to replicate the analyses.

**Software**: [JASP](https://jasp-stats.org/) v0.19.3.0  
**Reference**: Goss-Sampson, M. A. (2025). Statistical Analysis in JASP: A Guide for Students (7th ed.)

---

## Data Preparation

### 1. Import Data
- File → Open → Select CSV/Excel file
- Verify variable types are correctly detected

### 2. Variable Configuration
| Variable | Type in JASP | Notes |
|----------|-------------|-------|
| gender | Nominal | 0=Male, 1=Female |
| subject | Nominal | 0=Non-scientific, 1=Scientific |
| sector | Nominal | 0=Public, 1=Private |
| experience_years | Scale | Continuous |
| experience_sqrt | Scale | Square-root transformed |
| experience_cat | Ordinal | 4 levels |
| ai_adoption | Nominal | 0=No, 1=Yes |
| ai_frequency | Ordinal | 1-5 scale |
| barrier_cost | Nominal | 0=No, 1=Yes |
| barrier_availability | Nominal | 0=No, 1=Yes |
| barrier_skill | Nominal | 0=No, 1=Yes |
| barrier_language | Nominal | 0=No, 1=Yes |

---

## Analysis 1: Descriptive Statistics

### Prevalence Rates
**Menu**: Descriptives → Descriptive Statistics

**Setup**:
- Variables: All demographic and outcome variables
- Statistics: N, Mean, SD, Median, Mode
- Distribution: Frequency tables checked

**Output Used**:
- Sample demographics (Table 1)
- AI adoption rates
- Barrier prevalence (Table 4)

---

## Analysis 2: Chi-Square Tests (AI Adoption × Demographics)

### Gender × AI Adoption
**Menu**: Frequencies → Contingency Tables

**Setup**:
- Rows: gender
- Columns: ai_adoption
- Statistics: χ², Phi coefficient
- Cells: Counts, Row percentages

**Output**: χ²(1) = 0.15, p = .697, φ = -.028

### Subject × AI Adoption
**Menu**: Frequencies → Contingency Tables

**Setup**:
- Rows: subject
- Columns: ai_adoption
- Statistics: χ², Phi coefficient

**Output**: χ²(1) = 4.22, p = .040, φ = .15 ✓ Significant

### Sector × AI Adoption
**Menu**: Frequencies → Contingency Tables

**Setup**:
- Rows: sector
- Columns: ai_adoption
- Statistics: χ², Phi coefficient

**Output**: χ²(1) = 0.11, p = .744, φ = -.024

### Experience × AI Adoption
**Menu**: Frequencies → Contingency Tables

**Setup**:
- Rows: experience_cat
- Columns: ai_adoption
- Statistics: χ², Cramér's V

**Output**: χ²(3) = 6.57, p = .087, V = .186

---

## Analysis 3: Non-Parametric Group Comparisons (AI Frequency)

### Assumption Testing
**Menu**: Descriptives → Descriptive Statistics

**Setup**:
- Variables: ai_frequency
- Split by: Each demographic variable
- Distribution: Shapiro-Wilk test

**Result**: All p < .001 → Use non-parametric tests

### Mann-Whitney U Tests (Binary Groups)

**Menu**: T-Tests → Independent Samples T-Test

**Setup**:
- Dependent: ai_frequency
- Grouping: gender (or subject, or sector)
- Tests: Mann-Whitney checked
- Effect Size: Rank biserial correlation

**Results Summary**:
| Comparison | U | p | r |
|------------|---|---|---|
| Gender | 5047 | .110 | -.132 |
| Subject | 3389 | .079 | .153 |
| Sector | 2287 | .153 | .152 |

### Kruskal-Wallis Test (Experience Categories)

**Menu**: ANOVA → One-Way ANOVA (Non-parametric)

**Setup**:
- Dependent: ai_frequency
- Factor: experience_cat
- Dunn's post-hoc (if significant)

**Result**: H(3) = 2.30, p = .512, ε² = .012

---

## Analysis 4: Barrier Prevalence by Demographics (Chi-Square)

### Cost × Gender
**Menu**: Frequencies → Contingency Tables

**Setup**:
- Rows: gender
- Columns: barrier_cost
- Statistics: χ², Phi

**Output**: χ²(1) = 20.72, p < .001, φ = .331 ✓ Significant

### Cost × Sector
**Output**: χ²(1) = 7.14, p = .008, φ = .194 ✓ Significant

### All Other Combinations
Repeat for each barrier × demographic combination (16 total tests)

See Table 5 in paper for complete results.

---

## Analysis 5: Co-occurrence Analysis

### Pairwise Barrier Associations
**Menu**: Frequencies → Contingency Tables

For each barrier pair (6 combinations):

**Setup**:
- Rows: barrier_1 (e.g., barrier_cost)
- Columns: barrier_2 (e.g., barrier_skill)
- Statistics: χ², Phi coefficient, Odds ratio

### Key Result: Cost × Skill
**Output**:
- χ²(1) = 11.4, p < .001
- φ = -.246 (negative association)
- OR = 0.289, 95% CI [0.121, 0.594]

**Interpretation**: Educators with cost barriers have 71% lower odds of also reporting skill barriers.

### All Pairwise Results (Table 6)
| Pair | χ² | p | φ |
|------|-----|---|---|
| Cost × Skill | 11.4 | <.001 | -.246 |
| Availability × Skill | 2.87 | .090 | -.123 |
| Cost × Availability | 0.51 | .477 | -.052 |
| Cost × Language | 1.27 | .259 | .082 |
| Availability × Language | 0.14 | .704 | .027 |
| Skill × Language | 0.72 | .394 | .067 |

---

## Analysis 6: Hierarchical Cluster Analysis

### Setup
**Menu**: Machine Learning → Clustering → Hierarchical Clustering

**Variables**:
- barrier_cost
- barrier_availability  
- barrier_skill
- barrier_language

**Settings**:
| Parameter | Value |
|-----------|-------|
| Linkage Method | McQuitty (WPGMA) |
| Distance Metric | Euclidean |
| Cluster Selection | BIC optimization |
| Standardization | Z-scores |

### Output Options
- ✓ Cluster means table
- ✓ Dendrogram
- ✓ Cluster information (size, silhouette)
- ✓ BIC plot
- ✓ Within/between cluster SS

### Results
**Optimal Clusters**: 8

**Model Fit**:
- R² = 0.778 (77.8% variance explained)
- Average Silhouette = 0.650

**Cluster Sizes**: See Table 7

### Export Cluster Membership
- Add predicted cluster to data
- Save as new variable: `cluster`

---

## Analysis 7: Cluster × Demographics

### Collapse Clusters for Analysis
Create new variable `cluster_group`:
- Group A: Clusters 1 + 7 (n=128)
- Group B: Cluster 2 (n=38)
- Group C: Clusters 3 + 5 (n=11)
- Group D: Clusters 4 + 6 + 8 (n=12)

### Chi-Square: Cluster Group × Gender
**Menu**: Frequencies → Contingency Tables

**Output**: χ²(3) = 23.03, p < .001, V = .349 ✓ Significant

### Chi-Square: Cluster Group × Other Demographics
- Subject: χ²(3) = 2.43, p = .488, V = .113
- Sector: χ²(3) = 3.50, p = .321, V = .136

### ANOVA: Cluster Group × Experience
**Menu**: ANOVA → One-Way ANOVA

**Setup**:
- Dependent: experience_sqrt
- Factor: cluster_group
- Post-hoc: Games-Howell

**Output**: F(3, 185) = 2.80, p = .041, ω² = .028 ✓ Significant (small effect)

---

## Effect Size Interpretation Guide

| Statistic | Small | Medium | Large |
|-----------|-------|--------|-------|
| φ (phi) | .10 | .30 | .50 |
| Cramér's V (df=1) | .10 | .30 | .50 |
| Cramér's V (df=2) | .07 | .21 | .35 |
| Cramér's V (df=3) | .06 | .17 | .29 |
| r (rank-biserial) | .10 | .30 | .50 |
| ω² | .01 | .06 | .14 |

Reference: Cohen (1988)

---

## Saving and Exporting

### Save JASP File
File → Save → analysis.jasp

### Export Results Tables
- Right-click table → Copy as HTML/LaTeX
- Or: File → Export Results

### Export Data with Cluster Variable
File → Export Data → CSV

---

## Replication Checklist

- [ ] Data imported correctly
- [ ] Variable types configured
- [ ] Descriptive statistics run
- [ ] Chi-square tests for adoption
- [ ] Non-parametric frequency tests
- [ ] Barrier prevalence by demographics
- [ ] Co-occurrence analysis (6 pairs)
- [ ] Hierarchical clustering (8 clusters)
- [ ] Cluster validation metrics
- [ ] Cluster × demographics tests
- [ ] Results exported
