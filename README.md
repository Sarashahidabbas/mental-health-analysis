
# Sheng Mental Health Support: Exploratory Analysis of Code-Switched Mental Health Conversations

**Author:** Sara Shahid Abbas  
**Research Area:** Digital Mental Health, Computational Health Research, Mental Health Communication  
**Programming Language:** Python  
**Dataset:** Strathmore University Sheng Mental Health Dataset (2025)  
**Repository:** [GitHub - Mental Health Analysis](https://github.com/Sarashahidabbas/mental-health-analysis)

---

## 1. Abstract

Mental health communication is influenced by language, culture and social context. In multilingual communities, individuals frequently express psychological distress through a combination of languages, informal expressions and culturally specific terminology. These communication patterns present challenges for digital mental health systems, particularly those developed around standardized English-language expressions.

This project presents an exploratory computational analysis of mental health help-seeking conversations using the Strathmore University Sheng Mental Health Dataset (2025). The analysis focuses on conversations involving Sheng-English code-switching, a linguistic practice associated with everyday communication in Kenya.

The analytical sample consists of 198 unique user-assistant dialogue pairs. Python was used to preprocess conversational records, remove duplicate entries and prepare the data for exploratory thematic classification. A predefined keyword-based classification approach was applied to identify recurring mental health-related themes, including stress, anxiety, depression, hopelessness, self-harm, interpersonal violence, grief and trauma.

The reported findings indicate that stress, anxiety and everyday life pressures represent the largest thematic category, accounting for 58.6% of the analytical sample. Depression and hopelessness account for 11.6%, while self-harm and suicidal ideation account for 8.6%.

The project also explores reported assistant response patterns, including emotional validation, social connection, professional referrals and general coping suggestions.

The findings provide an exploratory perspective on multilingual mental health communication and highlight the importance of culturally responsive approaches to digital mental health research.

The analysis is descriptive and does not establish clinical diagnoses, validate automated mental health screening or demonstrate the effectiveness of conversational interventions.

---

## 2. Background and Research Rationale

Mental health is an important public health concern, particularly in communities where access to professional psychological assessment and support is limited.

Digital mental health technologies provide opportunities for individuals to access health information, express emotional concerns and seek preliminary support through online communication platforms.

Conversational artificial intelligence systems are increasingly being explored for mental health information and supportive communication. However, their ability to interpret psychological concerns depends partly on the language and communication patterns represented in their underlying datasets.

In multilingual societies, individuals frequently switch between languages during everyday communication. Psychological distress might be expressed through informal phrases, local terminology or indirect descriptions rather than standardized clinical language.

Sheng provides an important example of this linguistic variation. Commonly associated with urban Kenyan communities, Sheng incorporates elements of Swahili, English and other linguistic influences.

These expressions present challenges for automated text-processing approaches. Classification systems based primarily on standardized English terminology might fail to recognize culturally specific descriptions of emotional distress.

Understanding these communication patterns is relevant to the development of inclusive and culturally responsive digital mental health technologies.

This project examines mental health-related conversational content through exploratory computational text analysis, with particular attention to code-switching, thematic patterns and conversational support strategies.

---

## 3. Research Problem

Digital mental health systems face challenges when interpreting informal, multilingual and culturally situated expressions of psychological distress.

Individuals might describe anxiety, hopelessness, interpersonal difficulties or emotional distress through expressions that differ from conventional psychiatric terminology.

These differences raise concerns about the ability of automated text-processing systems to recognize mental health-related communication across linguistic and cultural contexts.

This project addresses the following research questions:

1. What mental health-related themes appear in the analysed Sheng-English conversations?
2. Which psychological distress categories are most frequently identified through exploratory keyword-based classification?
3. What types of conversational support are reported in assistant responses?
4. What challenges arise when predefined keyword-based methods are applied to code-switched mental health communication?
5. How might culturally responsive language processing contribute to future digital mental health research?

---

## 4. Research Objectives

The primary objective is to explore patterns of mental health help-seeking communication within a multilingual conversational dataset.

The specific objectives are:

- To preprocess and organize Sheng-English mental health conversations using Python.
- To identify recurring expressions associated with psychological distress.
- To classify user prompts into predefined exploratory mental health categories.
- To examine the distribution of identified themes within the analytical sample.
- To explore conversational support strategies represented in assistant responses.
- To identify limitations associated with keyword-based classification of multilingual text.
- To consider implications for culturally responsive digital mental health research.

---

## 5. Dataset Description

**Dataset:** Strathmore University Sheng Mental Health Dataset (2025).

**Analytical sample:** 198 unique user-assistant dialogue pairs.

The dataset contains conversational exchanges involving mental health concerns expressed through Sheng-English communication.

### 5.1 Analytical unit

The primary analytical unit is the unique user-assistant dialogue pair.

Duplicate dialogue pairs were removed during preprocessing to reduce repeated records.

The distinction between individual user prompts, assistant responses and complete multi-turn conversations is important when interpreting the reported frequencies.

The published analysis should specify whether each dialogue pair represents a complete conversation or a selected user-assistant exchange.

### 5.2 Data components

The analysis considers two main components:

**User prompts**

These contain questions, concerns and personal experiences expressed by users. They provide the primary material for exploring mental health-related themes.

**Assistant responses**

These contain responses associated with the user prompts. They provide material for examining supportive communication patterns, including emotional validation, social connection and referrals.

### 5.3 Dataset limitations

The dataset represents conversational material rather than clinically assessed patient records.

Consequently, identified themes should not be interpreted as estimates of mental health prevalence in Kenya or any other population.

---

## 6. Methodology

The project follows an exploratory computational text-analysis approach involving data preprocessing, keyword-based classification and descriptive statistical analysis.

### 6.1 Data preprocessing

Python was used to process the conversational dataset.

The preprocessing workflow involved:

- Loading structured conversational records.
- Extracting user prompts and assistant responses.
- Organizing dialogue pairs into a consistent analytical format.
- Identifying and removing duplicate entries.
- Assigning unique identifiers to retained records.
- Preparing structured data for thematic analysis.

The objective was to establish a consistent dataset for subsequent exploratory analysis.

### 6.2 Text preparation

Conversational text frequently contains variations in spelling, punctuation and sentence structure.

The analysis involved organizing the available text fields and preparing them for keyword-based classification.

An important consideration in multilingual text analysis is the preservation of original linguistic expressions.

Excessive text normalization might remove culturally meaningful terminology or change the context in which psychological concerns are expressed.

Future development should include a documented language-normalization procedure that preserves the original conversational material.

### 6.3 Exploratory thematic classification

A predefined keyword-based classification approach was used to identify mental health-related themes in user prompts.

The classification framework included seven categories:

| Category | Description |
|---|---|
| Stress, anxiety and life pressure | Expressions associated with worry, anxiety, stress and everyday pressures |
| Depression and hopelessness | Expressions involving sadness, hopelessness and depressive feelings |
| Self-harm and suicidal ideation | Expressions associated with self-harm or suicidal thoughts |
| Anger and emotional control | Expressions involving anger, frustration and emotional regulation |
| Domestic and family violence | References to interpersonal violence and unsafe family environments |
| Grief and bereavement | Expressions associated with loss and bereavement |
| Trauma and PTSD | References to traumatic experiences and trauma-related distress |

The classification process used predefined keywords to identify relevant expressions within user prompts.

Each record was assigned a thematic category according to the classification rules implemented in the Python script.

**Methodological clarification:** Keyword-based classification is an exploratory text-analysis technique. It does not establish clinical diagnoses or confirm the presence of psychiatric disorders.

The classification approach also has limitations:

- A keyword might appear without representing the corresponding mental health concern.
- Different expressions might communicate similar psychological experiences.
- Cultural context might influence the meaning of specific words.
- A single prompt might contain multiple mental health themes.
- Predefined categories might fail to capture expressions outside the keyword vocabulary.

Unclassified prompts should be retained as a separate category rather than automatically assigned to stress or anxiety.

Where multiple themes occur in a single prompt, future analysis should consider multi-label classification or a clearly documented primary-theme hierarchy.

### 6.4 Descriptive statistical analysis

Frequency counts and percentages were used to summarize the reported distribution of mental health-related themes.

The percentage calculation follows:

Percentage = (Frequency of identified category / Total analytical sample) × 100

The resulting distributions provide an overview of the themes identified within the available conversational sample.

### 6.5 Assistant response analysis

A separate exploratory component examines the types of support strategies reported in assistant responses.

The reported categories include:

- Peer validation and social connection.
- General therapy or counsellor referrals.
- Self-care and daily coping suggestions.
- Local crisis and hotline referrals.

These categories provide a framework for examining supportive communication within the dataset.

The assistant response findings require a separately documented classification procedure and reproducible calculations. They should not be interpreted as independently validated results until the corresponding analysis code is available.

---

## 7. Results and Preliminary Findings

### 7.1 Distribution of mental health-related themes

The existing project reports the following thematic distribution across 198 dialogue pairs.

| Mental health theme | Frequency | Percentage |
|---|---:|---:|
| Stress, anxiety and life pressure | 116 | 58.6% |
| Depression and hopelessness | 23 | 11.6% |
| Self-harm and suicidal ideation | 17 | 8.6% |
| Anger and emotional control | 16 | 8.1% |
| Domestic and family violence | 15 | 7.6% |
| Grief and bereavement | 7 | 3.5% |
| Trauma and PTSD | 4 | 2.0% |
| **Total** | **198** | **100%** |

**Interpretation**

Stress, anxiety and everyday life pressures represent the largest reported category.

Depression and hopelessness form the second-largest category, followed by self-harm and suicidal ideation.

These findings indicate that the analysed conversational sample contains a range of psychological concerns, including everyday stress, emotional difficulties and potentially high-risk expressions.

The distribution describes the contents of the available dataset. It does not establish population-level prevalence or clinical severity.

**Verification note:** These frequencies should be recalculated from the final cleaned dataset before being treated as verified research findings.

### 7.2 Reported assistant response patterns

The existing project also reports the following distribution of assistant response strategies.

| Support strategy | Frequency | Percentage |
|---|---:|---:|
| Peer validation and social connection | 131 | 66.2% |
| General therapy or counsellor referral | 38 | 19.2% |
| Self-care and daily coping habits | 15 | 7.6% |
| Local crisis and hotline referral | 14 | 7.1% |

**Interpretation**

Peer validation and social connection represent the largest reported response category.

Professional referrals and general coping suggestions also appear within the reported response patterns.

These observations provide an initial opportunity to examine how conversational systems address emotional concerns and communicate different forms of support.

However, the presence of supportive language does not establish the clinical appropriateness, safety or effectiveness of an assistant response.

**Verification note:** These figures must be reproduced using a documented assistant-response classification script before publication as verified findings.

---

## 8. Technical Implementation

Python was used as the primary programming language for data preparation and exploratory analysis.

The technical workflow focuses on structured conversational data processing and rule-based text classification.

### Technologies

- Python: Primary programming language.
- Pandas: Structured data manipulation and tabular analysis.
- JSONL processing: Reading conversational records.
- Rule-based text classification: Exploratory identification of mental health themes.
- Matplotlib: Data visualization, where implemented.
- CSV: Export of cleaned analytical datasets.

### Computational workflow

The analytical workflow consists of:

1. Importing conversational records.
2. Extracting user and assistant text.
3. Identifying duplicate dialogue pairs.
4. Preparing structured analytical records.
5. Applying predefined thematic keyword categories.
6. Calculating descriptive frequencies and percentages.
7. Preparing thematic distribution tables and visualizations.
8. Examining reported assistant response patterns.

The published Python script currently focuses on preprocessing and user-prompt classification. Full reproducibility of assistant response findings requires an additional documented analysis component.

---

## 9. Methodological Limitations

Several limitations should be considered when interpreting the findings.

### 9.1 Limited analytical sample

The project examines 198 unique dialogue pairs.

This provides an opportunity for exploratory analysis but does not support broad generalization to other populations or geographical settings.

### 9.2 Keyword-based classification

Predefined keywords introduce the possibility of false-positive and false-negative classifications.

Some expressions might not match the selected vocabulary even when they communicate psychological distress.

Other expressions might match a keyword without representing the corresponding mental health concern.

### 9.3 Overlapping mental health themes

Psychological concerns frequently overlap.

A single conversation might involve anxiety, family conflict, grief and depression.

A single-label classification approach might not adequately represent these overlapping experiences.

### 9.4 Code-switching and linguistic variation

Sheng-English communication involves linguistic variation and context-dependent meanings.

Automated approaches developed for standardized English might fail to recognize informal or culturally specific expressions.

### 9.5 Limited clinical validation

The thematic categories are exploratory analytical classifications.

They do not represent clinical diagnoses, validated screening results or psychiatric assessments.

### 9.6 Assistant response evaluation

The reported assistant response categories require a reproducible classification procedure.

The analysis does not establish whether individual responses were safe, clinically appropriate or effective.

### 9.7 Dataset representativeness

The findings are limited to the available conversational dataset.

They should not be generalized to all Kenyan communities, young adults or individuals experiencing mental health difficulties.

---

## 10. Ethical Considerations

Research involving mental health conversations requires careful attention to privacy, confidentiality and responsible interpretation.

The project follows several important research considerations:

- Respecting the original dataset's licence and permitted research use.
- Avoiding unnecessary disclosure of potentially identifiable information.
- Protecting sensitive conversational content.
- Distinguishing exploratory classification from clinical diagnosis.
- Avoiding unsupported claims about treatment effectiveness.
- Recognizing the risks associated with automated interpretation of self-harm and suicidal ideation expressions.

Any future clinical application would require appropriate ethical review, human oversight and safety evaluation.

This repository is intended for research and educational purposes. The analytical methods are not designed to replace professional mental health assessment or clinical decision-making.

---

## 11. Research Implications

### 11.1 Culturally responsive digital mental health communication

The project highlights the importance of examining how cultural and linguistic context influences the expression of psychological distress.

Future digital mental health systems should be evaluated across different linguistic communities rather than assuming standardized English-language expressions adequately represent mental health communication.

### 11.2 Multilingual natural language processing

Further research could investigate more advanced approaches for processing code-switched conversational data.

Potential approaches include:

- Multilingual language models.
- Context-sensitive text classification.
- Linguistic feature extraction.
- Human-annotated thematic datasets.
- Cross-language model evaluation.

These methods require appropriate training data and independent performance assessment.

### 11.3 Human validation of automated classifications

Future research could introduce manual annotation by trained researchers.

Inter-rater agreement could be assessed using Cohen's kappa or another suitable reliability measure.

Classification performance could then be evaluated using precision, recall, F1-score and confusion matrices.

### 11.4 Safety evaluation of digital mental health responses

The presence of self-harm and suicidal ideation themes highlights the importance of examining how conversational systems respond to potentially high-risk expressions.

Future research should assess whether responses recognize distress, avoid harmful advice and provide suitable pathways towards qualified human support.

---

## 12. Future Research Directions

The current project provides a starting point for several methodological extensions.

Potential future investigations include:

1. Developing a human-annotated Sheng-English mental health text dataset.

2. Comparing keyword-based classification with multilingual machine-learning approaches.

3. Evaluating multilingual language models on code-switched conversational data.

4. Measuring classification performance through precision, recall, F1-score and confusion matrices.

5. Investigating the relationship between linguistic expression and identified psychological distress themes.

6. Evaluating assistant response quality through expert assessment.

7. Examining the role of culturally adapted communication in digital mental health support.

8. Developing reproducible analytical pipelines for multilingual healthcare text.

These extensions would support more rigorous computational and applied digital mental health research.

---

## 13. Repository Structure

```text
mental-health-analysis/
│
├── scripts/
│   └── clean_dataset.py
│
├── training_data.jsonl
├── blog_post.md
├── requirements.txt
├── README.md
└── LICENSE
```

The directory structure should reflect the actual repository files. If the dataset is stored in a separate `data/` directory, update the structure and preprocessing paths accordingly.

---

## 14. Installation and Reproducibility

Clone the repository:

```bash
git clone https://github.com/Sarashahidabbas/mental-health-analysis.git

cd mental-health-analysis
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Confirm that the dataset is available at the path expected by the preprocessing script.

If the script expects `data/training_data.jsonl` and the file is stored in the repository root, create the directory and copy the file:

```bash
mkdir -p data

cp training_data.jsonl data/training_data.jsonl
```

Run the preprocessing script:

```bash
python scripts/clean_dataset.py
```

Review the generated output files and confirm that the final number of retained records matches the reported analytical sample.

For reproducible research, the final repository should document the Python version, package dependencies, dataset version and analysis instructions.

---

## 15. Conclusion

This project presents an exploratory computational analysis of mental health help-seeking conversations involving Sheng-English code-switching.

Using Python-based preprocessing and predefined keyword classification, the analysis examines the distribution of psychological concerns across 198 unique user-assistant dialogue pairs.

The reported findings identify stress, anxiety and everyday life pressures as the largest thematic category. Other reported categories include depression, hopelessness, self-harm, interpersonal violence, grief and trauma.

The project also explores reported assistant response patterns, with particular attention to emotional validation, social connection and referral-related communication.

An important research contribution is its focus on multilingual and culturally situated mental health communication. The work highlights the methodological challenges of interpreting informal language through automated text-processing approaches.

Although the current analysis is exploratory, it provides a foundation for further investigation involving multilingual natural language processing, human-validated thematic classification and the evaluation of digital mental health communication.

---

## 16. Author Information

**Sara Shahid Abbas**

Clinical Researcher | Digital Health | Computational Healthcare Research

**GitHub:**  
https://github.com/Sarashahidabbas

**LinkedIn:**  
https://www.linkedin.com/in/drsarashahidabbas/

**Research Interests**

- Digital health and healthcare innovation.
- Computational analysis of healthcare data.
- Mental health communication.
- Multilingual natural language processing.
- Artificial intelligence applications in medicine.
- Clinical research and evidence-based healthcare.

---

## 17. Disclaimer

This repository is intended for exploratory research and educational purposes.

The analytical categories do not represent clinical diagnoses or validated mental health screening results.

The findings should not be used to guide individual mental health assessment or treatment.

The project does not establish the clinical effectiveness or safety of conversational artificial intelligence systems.

All interpretations should be considered within the limitations of the dataset and analytical methodology.

---

## 18. Dataset Reference

**Dataset:** Strathmore University Sheng Mental Health Dataset (2025).

Please consult the original dataset publication for the complete bibliographic reference, DOI, licensing information and data-use conditions.

The exact dataset citation should be added here after verification.
