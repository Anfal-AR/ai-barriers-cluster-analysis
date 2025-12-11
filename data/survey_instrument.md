# Survey Instrument

## Overview

This document contains the original survey instrument used for data collection. The survey was administered in Arabic via face-to-face paper surveys from April to August 2024.

**Total Items**: 7 questions  
**Administration**: Face-to-face paper survey  
**Language**: Arabic (translated to English below)

---

## Original Survey (Arabic + English Translation)

### رؤى المعلمين حول أدوات الذكاء الاصطناعي: استبيان
### Teachers' Perspectives on AI Tools: Survey

---

### Question 1: Gender / الجنس

**Arabic**: الجنس

**English**: Gender

**Response Type**: Short answer text (open-ended)

**Coding**: Male (ذكر) → 0, Female (أنثى) → 1

---

### Question 2: Educational Qualification / ما الشهادة العلمية التي حصلت عليها؟

**Arabic**: ما الشهادة العلمية التي حصلت عليها؟

**English**: What is your graduation degree?

**Response Type**: Short answer text (open-ended)

**Note**: Collected but not used as primary variable in analysis

---

### Question 3: Teaching Experience / كم عدد سنوات خبرتك في التدريس؟

**Arabic**: كم عدد سنوات خبرتك في التدريس؟

**English**: How many years of teaching experience do you have?

**Response Type**: Short answer text (numeric)

**Coding**: 
- Raw: 1–28 years (continuous)
- Transformed: Square-root transformation for normality
- Categorical: ≤5 years (Early-career), 6-10 years (Mid-career), 11-15 years (Experienced), ≥16 years (Veteran)

---

### Question 4: Educational Sector / قطاع التعليم: حكومي/خاص

**Arabic**: قطاع التعليم: حكومي/خاص

**English**: Educational stage/sector: Government/Private

**Response Type**: Short answer text

**Coding**: Public (حكومي) → 0, Private (خاص) → 1

---

### Question 5: Teaching Subject / المادة التي تدرّسها

**Arabic**: المادة التي تدرّسها

**English**: Teaching subject

**Response Type**: Short answer text (open-ended)

**Coding (derived)**:
- Scientific (علمي) → 1: Mathematics, Sciences, Computer Studies
- Non-scientific (غير علمي) → 0: Languages (Arabic, English), Social Studies, Humanities, Arts

---

### Question 6: AI Usage / هل تستخدم احد ادوات الذكاء الاصطناعي في عملك

**Arabic**: 
هل تستخدم احد ادوات الذكاء الاصطناعي في عملك (دوماً، أحياناً، نادراً، لا أستخدم)

**English**: 
Are you using AI tools? How often (always, often, sometimes, rarely, never, I don't use)

**Response Type**: Short answer text

**Coding**:
| Arabic | English | Code |
|--------|---------|------|
| لا أستخدم | Never / I don't use | 1 |
| نادراً | Rarely | 2 |
| أحياناً | Sometimes / Monthly | 3 |
| غالباً | Often / Weekly | 4 |
| دوماً | Always / Daily | 5 |

**Derived Variable**: AI Adoption (binary)
- 0 = Never/I don't use (code 1)
- 1 = Any usage (codes 2-5)

---

### Question 7: Barriers / هل واجهت عقبات عند استخدام أدوات الذكاء الاصطناعي في التعليم

**Arabic**: 
هل واجهت عقبات عند استخدام أدوات الذكاء الاصطناعي في التعليم (التوفر، الملاءمة، التكلفة، اللغة)؟

**English**: 
Have you encountered any barriers when using AI tools in education (cost, availability, skill, language)?

**Response Type**: Short answer text (open-ended)

**Content Analysis Coding**:

Each barrier type coded as binary (0 = Not mentioned, 1 = Mentioned)

| Barrier | Arabic Keywords | English Keywords |
|---------|-----------------|------------------|
| Cost | التكلفة، مالية، اشتراك، رسوم | Cost, financial, subscription, fees, budget |
| Availability | التوفر، عدم الاستقرار، تقني | Availability, unreliable, technical, access, infrastructure |
| Skill | المهارة، تدريب، كفاءة | Skill, training, competency, knowledge, proficiency |
| Language | اللغة، العربية، ترجمة | Language, Arabic, translation, non-English |

---

## Administration Protocol

### Setting
- Face-to-face paper surveys
- Conducted within school premises
- Administered by researcher

### Sampling
1. **School Selection**: 32 schools randomly selected from 72 total schools using stratified sampling
   - Stratification factors: Geographic location, school level (primary/middle/secondary), gender composition, sector (public/private)
   
2. **Participant Selection**: All educators currently teaching subject courses within selected schools were invited

### Consent
- Voluntary participation
- Anonymous responses
- No personal identifying data collected

### Quality Control
- Face-to-face administration allowed clarification of questions
- High response rates achieved
- 3 responses excluded for logical inconsistencies (reported no AI use but provided evaluative feedback)

---

## Translation Process

1. **Original Development**: Survey developed in Arabic
2. **Translation**: Translated to English by researcher (advanced proficiency)
3. **Review**: Subject-matter expert review for accuracy
4. **Validation**: Back-translation verification not formally conducted (noted as limitation)

---

## Ethical Considerations

- Study conducted in accordance with ethical research principles
- Informed consent obtained prior to survey completion
- No personally identifiable information collected
- Data stored securely with restricted access
