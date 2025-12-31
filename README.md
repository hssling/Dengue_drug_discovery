# Dengue Host-Directed Therapy Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

## 🦟 Overview

An integrated multi-omics and chemoinformatics pipeline for identifying host-directed therapy (HDT) targets in **severe dengue** (DHF/DSS). This addresses a critical unmet need: 390 million dengue infections annually with **no approved antivirals**.

## The Dengue Challenge

| Statistic | Value | Significance |
|-----------|-------|--------------|
| Annual infections | 390 million | Half the world at risk |
| Symptomatic cases | 96 million | Major healthcare burden |
| Severe dengue (DHF/DSS) | 500,000 | Require hospitalization |
| Annual deaths | 25,000 | Mostly children |
| Approved antivirals | **ZERO** | Critical unmet need |

### Why Host-Directed Therapy?

Severe dengue (DHF/DSS) is driven by **host immune dysregulation**, not high viral load:
- **Antibody-Dependent Enhancement (ADE):** Secondary infections worse
- **Cytokine storm:** TNF-α, IL-6, IL-10 surge
- **Vascular leak:** Plasma extravasation → shock
- **Coagulopathy:** Thrombocytopenia, bleeding

## 🔬 Key Findings

### Prioritized Targets
| Rank | Target | Score | Severity | Therapeutic Approach |
|------|--------|-------|----------|---------------------|
| 1 | VEGFA | 0.52 | DHF/DSS | Bevacizumab (anti-VEGF) |
| 2 | IL-6 | 0.48 | DHF/DSS | Tocilizumab |
| 3 | TNF | 0.45 | DHF/DSS | Anti-TNF (careful!) |
| 4 | C5 | 0.42 | DHF/DSS | Eculizumab |
| 5 | NLRP3 | 0.38 | DHF/DSS | MCC950/Colchicine |

### Repurposing Candidates
- **Tocilizumab** (anti-IL6R): Cytokine storm
- **Eculizumab** (anti-C5): Complement cascade
- **Baricitinib** (JAK): Cytokine signaling
- **Colchicine** (NLRP3): Inflammasome inhibition

## 📁 Project Structure

```
Dengue_HDT_Pipeline/
├── config/
│   └── dengue_config.yaml
├── data/
│   ├── gene_signature.csv
│   └── geo_datasets/
├── outputs/
│   ├── figures/
│   └── tables/
├── manuscripts/
├── docs/
├── scripts/
├── tests/
├── .github/workflows/
├── README.md
└── LICENSE
```

## 🚀 Quick Start

```bash
git clone https://github.com/hssling/Dengue_drug_discovery.git
cd Dengue_drug_discovery
pip install -r requirements.txt
python scripts/run_pipeline.py
```

## 👤 Author

**Dr. Siddalingaiah H S**  
Professor, Department of Community Medicine  
Shridevi Institute of Medical Sciences  
Email: hssling@yahoo.com  
ORCID: 0000-0002-4771-8285

## 📄 License

MIT License
