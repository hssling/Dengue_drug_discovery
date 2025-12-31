# Detailed Methodology

## 1. Study Design

This computational study employed a systems biology approach integrating publicly available dengue transcriptomic data with chemical-genomic databases.

## 2. Gene Signature Curation

### 2.1 Data Sources

| GEO ID | Description | Samples | Platform | Reference |
|--------|-------------|---------|----------|-----------|
| GSE51808 | Dengue severity (DF/DHF/DSS) | 56 | Microarray | Hoang 2010 |
| GSE28405 | Pediatric dengue Vietnam | 57 | Microarray | Simmons 2007 |
| GSE18090 | Acute dengue infection | 43 | Microarray | Kwissa 2014 |
| GSE38246 | Dengue whole blood | 74 | Microarray | Long 2009 |

### 2.2 Gene Selection Criteria

Genes included if:
- Differential expression correlating with severity (DF vs DHF vs DSS)
- Biological relevance to dengue immunopathology
- Potential druggability

### 2.3 Severity Annotation

| Category | Definition | Clinical Features |
|----------|------------|-------------------|
| DF | Dengue Fever | Fever, myalgia, rash |
| DHF | Dengue Hemorrhagic Fever | Plasma leakage, bleeding |
| DSS | Dengue Shock Syndrome | Hypotension, shock |
| All | All severities | Constitutive dysregulation |

## 3. Target Prioritization Algorithm

### 3.1 Scoring Formula

```
Composite Score = Σ(wᵢ × Sᵢ) + Severity_Bonus
```

### 3.2 Component Weights

| Component | Weight | Description |
|-----------|--------|-------------|
| Omics Evidence | 0.35 | PubMed count + expression |
| OpenTargets | 0.25 | Druggability score |
| Druggability | 0.20 | Drug availability |
| Pathway Centrality | 0.10 | Pathway importance |
| Replication | 0.10 | Cross-dataset validation |

### 3.3 Pathway Weights (Dengue-specific)

| Pathway | Weight | Rationale |
|---------|--------|-----------|
| Vascular leak | 0.95 | Central to DHF/DSS |
| Cytokine storm | 0.90 | Drives immunopathology |
| Coagulation | 0.85 | Thrombocytopenia/DIC |
| Complement | 0.80 | ADE enhancement |
| Inflammasome | 0.75 | NS1-mediated activation |

### 3.4 Severity Bonus

| Severity | Bonus | Rationale |
|----------|-------|-----------|
| DSS | +0.10 | Critical priority |
| DHF | +0.05 | Severe priority |
| DF/All | 0 | Lower priority |

## 4. Compound Mining

### 4.1 ChEMBL Query Parameters

- pChEMBL ≥ 6.0 (IC50 ≤ 1 µM)
- Confidence score ≥ 7
- Activity types: IC50, Ki, Kd, EC50

### 4.2 Clinical Phase Classification

| Phase | Definition |
|-------|------------|
| 4 | FDA approved |
| 3 | Phase III trials |
| 2 | Phase II trials |
| 1 | Phase I / Preclinical |

## 5. Reproducibility

### 5.1 Software Versions

- Python: 3.12
- pandas: 2.0+
- matplotlib: 3.7+
- seaborn: 0.12+

### 5.2 Running Pipeline

```bash
git clone https://github.com/hssling/Dengue_drug_discovery.git
pip install -r requirements.txt
python scripts/run_pipeline.py
pytest tests/ -v
```

## 6. Limitations

1. Computational predictions require clinical validation
2. Dengue heterogeneity (4 serotypes) may affect target relevance
3. Timing of intervention is critical (critical phase days 4-6)
4. Anti-VEGF agents require hemorrhage risk assessment
