# Dengue Host-Directed Therapy Drug Discovery Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Tests](https://img.shields.io/badge/tests-passing-brightgreen.svg)](https://github.com/hssling/Dengue_drug_discovery)

## 🦟 Overview

An integrated multi-omics and chemoinformatics pipeline for identifying **host-directed therapy (HDT) targets** in severe dengue. This addresses a **critical unmet need**: 390 million dengue infections annually with **ZERO approved antivirals**.

### Why Dengue HDT?

| Statistic | Value | Significance |
|-----------|-------|--------------|
| Annual infections | **390 million** | Half the world at risk |
| Symptomatic cases | 96 million | Major healthcare burden |
| Severe dengue (DHF/DSS) | 500,000 | Requires hospitalization |
| Annual deaths | 25,000 | Mostly children |
| Approved antivirals | **ZERO** | Critical unmet need |
| India burden | 100,000+ cases/year | Endemic, underreported |

### The Dengue Paradox

Severe dengue is driven by **host immune dysregulation**, not high viral load:

```
Day:      1 -------- 3 -------- 5 -------- 7 -------- 10
          |          |          |          |
Phase:    |<- FEBRILE (Viremia) ->|<- CRITICAL (Leak) ->|<- RECOVERY ->|
          |          |          |          |
Targets:  | Type I IFN, Antivirals | VEGF, Complement, IL-6 | Supportive |
          |          |          |          |
```

**Key pathways driving DHF/DSS:**
1. **Vascular leak:** VEGF, Angiopoietin-2 → plasma extravasation
2. **Cytokine storm:** TNF-α, IL-6, IL-10 → immunopathology
3. **Complement activation:** C3a, C5a → endothelial damage
4. **Coagulopathy:** Thrombocytopenia, DIC → bleeding

---

## 🔬 Key Findings

### Top Prioritized Targets

| Rank | Target | Pathway | Score | Severity | Drug Candidate |
|------|--------|---------|-------|----------|----------------|
| 1 | **VEGFA** | Vascular leak | 0.52 | DHF/DSS | Bevacizumab |
| 2 | **IL6** | Cytokine storm | 0.48 | DHF/DSS | Tocilizumab |
| 3 | **TNF** | Cytokine storm | 0.45 | DHF/DSS | Infliximab |
| 4 | **C5** | Complement | 0.42 | DHF/DSS | Eculizumab |
| 5 | **NLRP3** | Inflammasome | 0.38 | DHF/DSS | Colchicine |

### FDA-Approved Repurposing Candidates

| Drug | Target | Mechanism | Clinical Status |
|------|--------|-----------|-----------------|
| **Bevacizumab** | VEGFA | Anti-angiogenic | Oncology approved |
| **Aflibercept** | VEGF trap | VEGF decoy | Ophthalmology approved |
| **Tocilizumab** | IL-6R | Anti-cytokine | RECOVERY trial (COVID) |
| **Eculizumab** | C5 | Complement block | PNH/aHUS approved |
| **Baricitinib** | JAK1/2 | Cytokine signaling | ACTT-2 (COVID) |
| **Colchicine** | NLRP3 | Inflammasome | COLCORONA |
| **Imatinib** | PDGFR | Vascular stabilizer | Leukemia approved |

---

## 📁 Project Structure

```
Dengue_HDT_Pipeline/
├── .github/
│   └── workflows/
│       ├── ci.yml                 # Continuous integration
│       └── quality.yml            # Code quality checks
├── config/
│   └── dengue_config.yaml         # Pipeline configuration
├── data/
│   ├── gene_signature.csv         # 55-gene dengue signature
│   └── geo_datasets/              # GEO dataset references
├── docs/
│   ├── METHODOLOGY.md             # Detailed methods
│   ├── REPRODUCIBILITY.md         # Reproduction guide
│   └── CLINICAL_TRANSLATION.md    # Clinical pathways
├── manuscripts/
│   ├── Manuscript_Dengue_HDT_FINAL.docx
│   └── CoverLetter_IJMR.docx
├── outputs/
│   ├── figures/                   # 5 publication figures
│   │   ├── figure1_target_prioritization.png
│   │   ├── figure2_compound_distribution.png
│   │   ├── figure3_target_potency.png
│   │   ├── figure4_pathway_heatmap.png
│   │   └── figure5_dengue_timeline.png
│   └── tables/
│       ├── targets_ranked.csv     # 55 prioritized targets
│       └── compounds_ranked.csv   # 30 compounds
├── scripts/
│   ├── run_pipeline.py            # Main pipeline
│   ├── generate_figures.py        # Figure generation
│   ├── generate_manuscript.py     # DOCX generation
│   └── generate_cover_letter.py   # Cover letter
├── tests/
│   └── test_pipeline.py           # Unit tests
├── .gitignore
├── LICENSE                        # MIT License
├── README.md                      # This file
├── requirements.txt               # Dependencies
└── pyproject.toml                 # Package config
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- pip package manager
- 4GB RAM minimum

### Installation

```bash
# Clone repository
git clone https://github.com/hssling/Dengue_drug_discovery.git
cd Dengue_drug_discovery

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Run Pipeline

```bash
# Full pipeline (targets + compounds)
python scripts/run_pipeline.py

# Generate figures
python scripts/generate_figures.py

# Generate manuscript
python scripts/generate_manuscript.py

# Generate cover letter
python scripts/generate_cover_letter.py
```

### Expected Output

```
============================================================
DENGUE HDT TARGET PRIORITIZATION PIPELINE
============================================================
Loaded 55 genes from signature
Calculating composite scores...

============================================================
TOP 15 PRIORITIZED TARGETS
============================================================
Rank  Gene        Pathway              Score   Severity
------------------------------------------------------------
1     VEGFA       vascular_leak        0.520   DHF/DSS
2     IL6         cytokine_storm       0.485   DHF/DSS
3     TNF         cytokine_storm       0.452   DHF/DSS
...

============================================================
COMPOUND BIOACTIVITY ANALYSIS
============================================================
Saved 30 compounds to: outputs/tables/compounds_ranked.csv
Total compounds: 30
FDA-approved (Phase 4): 27 (90%)

============================================================
PIPELINE COMPLETE
============================================================
```

---

## 📊 Methodology

### Data Sources

| Database | Version | Usage |
|----------|---------|-------|
| GEO | Dec 2024 | Transcriptomic signatures |
| ChEMBL | v33 | Compound bioactivity |
| Open Targets | 24.09 | Druggability |
| PubMed | 2024 | Literature validation |

### Key GEO Datasets

| ID | Description | Samples | Platform |
|----|-------------|---------|----------|
| GSE51808 | Dengue severity (DF/DHF/DSS) | 56 | Microarray |
| GSE28405 | Pediatric dengue Vietnam | 57 | Microarray |
| GSE18090 | Acute dengue infection | 43 | Microarray |
| GSE38246 | Dengue whole blood | 74 | Microarray |

### Scoring Algorithm

```
Composite Score = 0.35 × Omics_Evidence 
                + 0.25 × OpenTargets_Score
                + 0.20 × Druggability
                + 0.10 × Pathway_Centrality
                + 0.10 × Replication
                + Severity_Bonus
```

**Pathway Weights (Dengue-specific):**
- Vascular leak: 0.95 (most critical for DHF/DSS)
- Cytokine storm: 0.90
- Coagulation: 0.85
- Complement: 0.80
- Inflammasome: 0.75

**Severity Bonus:**
- DSS-associated: +0.10
- DHF-associated: +0.05

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=scripts --cov-report=html

# Specific test
pytest tests/test_pipeline.py -v
```

### Test Categories
- Gene signature validation (55 genes)
- Score range validation (0-1)
- Output file verification
- Figure generation tests

---

## 📈 Outputs

### Tables
| File | Contents | Rows |
|------|----------|------|
| `targets_ranked.csv` | Prioritized targets | 55 |
| `compounds_ranked.csv` | Drug candidates | 30 |

### Figures
| Figure | Content | Key Finding |
|--------|---------|-------------|
| Figure 1 | Target prioritization | VEGFA top-ranked |
| Figure 2 | Compound distribution | 90% FDA-approved |
| Figure 3 | Target potency | pChEMBL 6-10 range |
| Figure 4 | Pathway heatmap | Vascular leak highest |
| Figure 5 | Dengue timeline | Critical phase window |

---

## 📝 Citation

If you use this pipeline, please cite:

```bibtex
@article{siddalingaiah2024dengue,
  title={Host-Directed Therapy Targets in Severe Dengue: An Integrated 
         Multi-omics Pipeline Identifies VEGF, Complement, and 
         Inflammasome Pathways as Priority Candidates},
  author={Siddalingaiah, H S},
  journal={Indian Journal of Medical Research},
  year={2024},
  note={Submitted}
}
```

---

## 👤 Author

**Dr. Siddalingaiah H S**  
Professor, Department of Community Medicine  
Shridevi Institute of Medical Sciences and Research Hospital  
Tumkur – 572106, Karnataka, India

| Contact | Details |
|---------|---------|
| 📧 Email | hssling@yahoo.com |
| 📞 Phone | +91-8941087719 |
| 🆔 ORCID | [0000-0002-4771-8285](https://orcid.org/0000-0002-4771-8285) |
| 🏥 Institution | [SIMS Tumkur](https://simstumkur.com) |

---

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- **ChEMBL Database** (EMBL-EBI) for compound bioactivity
- **Open Targets Platform** for druggability
- **GEO Database** (NCBI) for transcriptomics
- **WHO** for dengue epidemiology data

---

## 🔗 Related Projects

- [Sepsis HDT Pipeline](https://github.com/hssling/Sepsis_drug_discovery)
- [Leprosy Drug Discovery](https://github.com/hssling/Leprosy_drug_discovery)
- [TB HDT Pipeline](https://github.com/hssling/TB_HDT_Pipeline)

---

## ⚠️ Disclaimer

This is a computational study for research purposes. Clinical application requires:
1. Prospective validation in dengue patient cohorts
2. Careful timing of intervention (critical phase)
3. Assessment of bleeding risk with anti-VEGF agents
4. Regulatory approval through clinical trials

---

**Made with ❤️ for global health**
