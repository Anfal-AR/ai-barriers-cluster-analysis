# Data Dictionary

## Overview

This document describes all variables collected and derived for the study "Hierarchical Cluster Analysis of AI Implementation Constraints in Education."

**Sample**: N = 189 K-12 educators  
**Collection Period**: April–August 2024  
**Method**: Face-to-face paper surveys (Arabic)  
**Original Responses**: 192 (3 excluded for logical inconsistencies)

---

## Demographic Variables

### 1. Gender
| Attribute | Value |
|-----------|-------|
| Variable name | `gender` |
| Type | Categorical (binary) |
| Source | Survey Q1 |
| Coding | 0 = Male, 1 = Female |

| Category | n | % |
|----------|---|---|
| Male | 98 | 51.9% |
| Female | 91 | 48.1% |

---

### 2. Teaching Subject
| Attribute | Value |
|-----------|-------|
| Variable name | `subject` |
| Type | Categorical (binary, derived) |
| Source | Survey Q5 (open-ended, recoded) |
| Coding | 0 = Non-scientific, 1 = Scientific |

**Classification Schema**:
- **Scientific**: Mathematics, Sciences, Computer Studies
- **Non-scientific**: Languages (Arabic, English), Social Studies, Humanities, Arts

| Category | n | % |
|----------|---|---|
| Non-scientific | 125 | 66.1% |
| Scientific | 64 | 33.9% |

---

### 3. Educational Sector
| Attribute | Value |
|-----------|-------|
| Variable name | `sector` |
| Type | Categorical (binary) |
| Source | Survey Q4 |
| Coding | 0 = Public, 1 = Private |

| Category | n | % |
|----------|---|---|
| Public | 154 | 81.5% |
| Private | 35 | 18.5% |

---

### 4. Teaching Experience (Continuous)
| Attribute | Value |
|-----------|-------|
| Variable name | `experience_years` |
| Type | Continuous |
| Source | Survey Q3 |
| Range | 1–28 years |
| Transformation | Square-root transformed for normality (`experience_sqrt`) |

---

### 5. Teaching Experience (Categorical)
| Attribute | Value |
|-----------|-------|
| Variable name | `experience_cat` |
| Type | Categorical (ordinal, derived) |
| Source | Derived from `experience_years` |
| Coding | 1 = Early-career, 2 = Mid-career, 3 = Experienced, 4 = Veteran |

| Category | Years | n | % |
|----------|-------|---|---|
| Early-career | ≤5 | 36 | 19.0% |
| Mid-career | 6–10 | 49 | 25.9% |
| Experienced | 11–15 | 56 | 29.6% |
| Veteran | ≥16 | 48 | 25.4% |

---

## AI Integration Variables

### 6. AI Adoption
| Attribute | Value |
|-----------|-------|
| Variable name | `ai_adoption` |
| Type | Binary (derived) |
| Source | Derived from `ai_frequency` |
| Coding | 0 = Does not use AI, 1 = Uses AI |

| Category | n | % |
|----------|---|---|
| Non-adopter | 29 | 15.3% |
| Adopter | 160 | 84.7% |

---

### 7. AI Usage Frequency
| Attribute | Value |
|-----------|-------|
| Variable name | `ai_frequency` |
| Type | Ordinal |
| Source | Survey Q6 |
| Coding | 1 = Never, 2 = Rarely, 3 = Monthly, 4 = Weekly, 5 = Daily |

| Category | Code | n | % Total | % of AI Users |
|----------|------|---|---------|---------------|
| Never | 1 | 29 | 15.3% | — |
| Rarely | 2 | 37 | 19.6% | 23.1% |
| Monthly | 3 | 42 | 22.2% | 26.3% |
| Weekly | 4 | 50 | 26.5% | 31.3% |
| Daily | 5 | 29 | 15.3% | 18.1% |

**Descriptive Statistics**:
- Mean: 2.95 (SD = 1.32)
- Median: 3 (Monthly)
- Mode: 4 (Weekly)

---

## Barrier Variables

All barrier variables were derived from open-ended responses (Survey Q7) through systematic content analysis. Each barrier is coded as binary (0 = Not reported, 1 = Reported).

### 8. Cost Barrier
| Attribute | Value |
|-----------|-------|
| Variable name | `barrier_cost` |
| Type | Binary |
| Source | Survey Q7 (coded) |
| Coding | 0 = Not reported, 1 = Reported |

**Inclusion Criteria**: References to financial limitations, subscription fees, software costs, hardware expenses, budget constraints

| Category | n | % Total | % of AI Users |
|----------|---|---------|---------------|
| Not reported | 137 | 72.5% | — |
| Reported | 52 | 27.5% | 32.5% |

---

### 9. Availability Barrier
| Attribute | Value |
|-----------|-------|
| Variable name | `barrier_availability` |
| Type | Binary |
| Source | Survey Q7 (coded) |
| Coding | 0 = Not reported, 1 = Reported |

**Inclusion Criteria**: Platform unreliability, inconsistent AI outputs, technical variability, access issues, infrastructure problems

| Category | n | % Total | % of AI Users |
|----------|---|---------|---------------|
| Not reported | 146 | 77.2% | — |
| Reported | 43 | 22.8% | 26.9% |

---

### 10. Skill Barrier
| Attribute | Value |
|-----------|-------|
| Variable name | `barrier_skill` |
| Type | Binary |
| Source | Survey Q7 (coded) |
| Coding | 0 = Not reported, 1 = Reported |

**Inclusion Criteria**: Competency gaps, training needs, lack of knowledge, technical proficiency issues, professional development needs

| Category | n | % Total | % of AI Users |
|----------|---|---------|---------------|
| Not reported | 120 | 63.5% | — |
| Reported | 69 | 36.5% | 43.1% |

---

### 11. Language Barrier
| Attribute | Value |
|-----------|-------|
| Variable name | `barrier_language` |
| Type | Binary |
| Source | Survey Q7 (coded) |
| Coding | 0 = Not reported, 1 = Reported |

**Inclusion Criteria**: Inadequate Arabic support, language limitations, translation issues, non-English language needs

| Category | n | % Total | % of AI Users |
|----------|---|---------|---------------|
| Not reported | 174 | 92.1% | — |
| Reported | 15 | 7.9% | 9.4% |

---

## Derived Variables

### 12. Barrier Count
| Attribute | Value |
|-----------|-------|
| Variable name | `barrier_count` |
| Type | Count (0–4) |
| Source | Sum of four barrier indicators |
| Calculation | `barrier_cost + barrier_availability + barrier_skill + barrier_language` |

| Count | n | % |
|-------|---|---|
| 0 | 41 | 21.7% |
| 1 | 85 | 57.1%* |
| 2 | 60 | 40.2%* |
| 3 | 3 | 2.0%* |
| 4 | 1 | 0.5%* |

*Percentages among those with at least one barrier (n=148)

---

### 13. Any Barrier
| Attribute | Value |
|-----------|-------|
| Variable name | `any_barrier` |
| Type | Binary |
| Source | Derived from barrier indicators |
| Calculation | 1 if `barrier_count > 0`, else 0 |

| Category | n | % |
|----------|---|---|
| No barriers | 41 | 21.7% |
| At least one barrier | 148 | 78.3% |

---

### 14. Cluster Membership
| Attribute | Value |
|-----------|-------|
| Variable name | `cluster` |
| Type | Categorical (nominal) |
| Source | Hierarchical cluster analysis output |
| Method | McQuitty linkage, Euclidean distance, BIC optimization |

| Cluster | n | % | Profile Label |
|---------|---|---|---------------|
| 1 | 97 | 51.3% | Minimal Constraints |
| 2 | 38 | 20.1% | Cost-Dominant |
| 3 | 7 | 3.7% | Language-Constrained |
| 4 | 8 | 4.2% | Cost + Availability |
| 5 | 4 | 2.1% | Cost + Language |
| 6 | 2 | 1.1% | Multiple Constraints |
| 7 | 31 | 16.4% | Availability-Dominant |
| 8 | 2 | 1.1% | Availability + Language |

---

### 15. Cluster Group (Collapsed)
| Attribute | Value |
|-----------|-------|
| Variable name | `cluster_group` |
| Type | Categorical (nominal, derived) |
| Source | Collapsed from 8 clusters for demographic analysis |

| Group | Clusters Combined | n | Profile |
|-------|-------------------|---|---------|
| A | 1 + 7 | 128 | Minimal/single constraint |
| B | 2 | 38 | Cost-dominant |
| C | 3 + 5 | 11 | Language-involved |
| D | 4 + 6 + 8 | 12 | Availability/multiple |

---

## Missing Data

| Variable | Missing Values | % Missing | Imputation Method |
|----------|---------------|-----------|-------------------|
| All variables | ~4 per variable | <3% | Mean (continuous), Median (ordinal), Mode (categorical) |

---

## Data Quality Notes

1. **Exclusions**: 3 respondents excluded from original 192 for logical inconsistencies (reported no AI use but provided evaluative feedback suggesting proxy responses)

2. **Normality**: Shapiro-Wilk tests indicated significant departures from normality for frequency scores (all p < .001), justifying non-parametric analyses

3. **Variance Homogeneity**: Brown-Forsythe tests confirmed homogeneity of variances across groups (all p > .05)

4. **Translation**: Survey administered in Arabic; responses translated to English by researcher with advanced proficiency and subject-matter expert review

---

## Variable Relationships Summary

### Significant Associations

| Variable Pair | Test | Statistic | p-value | Effect Size |
|--------------|------|-----------|---------|-------------|
| Subject × AI Adoption | χ² | 4.22 | .040 | φ = .15 |
| Gender × Cost Barrier | χ² | 20.72 | <.001 | φ = .331 |
| Sector × Cost Barrier | χ² | 7.14 | .008 | φ = .194 |
| Cost × Skill (co-occurrence) | χ² | 11.4 | <.001 | φ = -.246 |
| Gender × Cluster Group | χ² | 23.03 | <.001 | V = .349 |
