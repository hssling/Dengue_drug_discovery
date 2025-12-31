"""
Generate publication-quality figures for Dengue HDT Pipeline
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
plt.style.use('seaborn-v0_8-whitegrid')

def figure1_target_prioritization():
    """Figure 1: Top 20 Target Prioritization with Severity Coloring"""
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'targets_ranked.csv')
    top20 = df.head(20)
    
    # Color by severity
    def get_color(sev):
        if 'DSS' in sev:
            return '#E74C3C'  # Red - critical
        elif 'DHF' in sev:
            return '#F39C12'  # Orange - severe
        elif sev == 'DF':
            return '#3498DB'  # Blue - mild
        else:
            return '#9B59B6'  # Purple - all
    
    colors = [get_color(s) for s in top20['Severity_Relevance']]
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    bars = ax.barh(range(len(top20)), top20['Composite_Score'], color=colors, edgecolor='black', linewidth=0.5)
    
    ax.set_yticks(range(len(top20)))
    ax.set_yticklabels(top20['Symbol'], fontsize=11, fontweight='bold')
    ax.invert_yaxis()
    
    ax.set_xlabel('Composite Score', fontsize=12, fontweight='bold')
    ax.set_title('Top 20 Host-Directed Therapy Targets for Severe Dengue\n(Colored by Clinical Severity)', fontsize=14, fontweight='bold')
    
    for i, (bar, val) in enumerate(zip(bars, top20['Composite_Score'])):
        ax.text(val + 0.01, i, f'{val:.3f}', va='center', fontsize=9)
    
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='#E74C3C', label='DHF/DSS (Critical)'),
        Patch(facecolor='#F39C12', label='DHF (Severe)'),
        Patch(facecolor='#3498DB', label='DF (Mild)'),
        Patch(facecolor='#9B59B6', label='All Stages')
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure1_target_prioritization.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: figure1_target_prioritization.png")

def figure2_compound_distribution():
    """Figure 2: Compound Distribution"""
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'compounds_ranked.csv')
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    phase_counts = df['Phase'].value_counts().sort_index(ascending=False)
    phase_labels = {4: 'FDA Approved', 3: 'Phase III', 2: 'Phase II', 1: 'Phase I'}
    
    colors = ['#27AE60', '#F1C40F', '#E67E22', '#E74C3C']
    wedges, texts, autotexts = axes[0].pie(
        phase_counts.values, 
        labels=[phase_labels.get(p, f'Phase {p}') for p in phase_counts.index],
        autopct='%1.1f%%',
        colors=colors[:len(phase_counts)],
        explode=[0.05 if p == 4 else 0 for p in phase_counts.index],
        shadow=True
    )
    axes[0].set_title('A. Clinical Development Phase\n(n={})'.format(len(df)), fontsize=12, fontweight='bold')
    
    target_counts = df.groupby('Related_Gene').size().sort_values(ascending=True).tail(10)
    axes[1].barh(range(len(target_counts)), target_counts.values, color='steelblue', edgecolor='black')
    axes[1].set_yticks(range(len(target_counts)))
    axes[1].set_yticklabels(target_counts.index, fontsize=10)
    axes[1].set_xlabel('Number of Compounds', fontsize=11)
    axes[1].set_title('B. Compounds per Target Gene', fontsize=12, fontweight='bold')
    
    for i, v in enumerate(target_counts.values):
        axes[1].text(v + 0.1, i, str(v), va='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure2_compound_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: figure2_compound_distribution.png")

def figure3_potency_by_target():
    """Figure 3: Compound Potency by Target"""
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'compounds_ranked.csv')
    
    potency_by_gene = df.groupby('Related_Gene')['pChEMBL'].agg(['mean', 'max', 'count'])
    potency_by_gene = potency_by_gene.sort_values('max', ascending=False).head(15)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(potency_by_gene)))
    
    bars = ax.barh(range(len(potency_by_gene)), potency_by_gene['max'], color=colors, edgecolor='black')
    
    ax.set_yticks(range(len(potency_by_gene)))
    ax.set_yticklabels(potency_by_gene.index, fontsize=11, fontweight='bold')
    ax.invert_yaxis()
    
    ax.set_xlabel('Maximum pChEMBL (Higher = More Potent)', fontsize=12, fontweight='bold')
    ax.set_title('Top 15 Dengue Targets by Compound Potency', fontsize=14, fontweight='bold')
    
    ax.axvline(x=6.0, color='red', linestyle='--', alpha=0.7, label='1 µM threshold')
    ax.axvline(x=8.0, color='green', linestyle='--', alpha=0.7, label='10 nM threshold')
    
    for i, (idx, row) in enumerate(potency_by_gene.iterrows()):
        ax.text(row['max'] + 0.1, i, f'{row["max"]:.1f}', va='center', fontsize=9)
    
    ax.legend(loc='lower right')
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure3_target_potency.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: figure3_target_potency.png")

def figure4_pathway_heatmap():
    """Figure 4: Pathway Analysis"""
    df = pd.read_csv(BASE_DIR / 'outputs' / 'tables' / 'targets_ranked.csv')
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 8))
    
    pathway_counts = df.groupby('Pathway').size().sort_values(ascending=True)
    pathway_scores = df.groupby('Pathway')['Composite_Score'].mean().sort_values(ascending=True)
    
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(pathway_counts)))
    axes[0].barh(range(len(pathway_counts)), pathway_counts.values, color=colors, edgecolor='black')
    axes[0].set_yticks(range(len(pathway_counts)))
    axes[0].set_yticklabels([p.replace('_', ' ').title() for p in pathway_counts.index], fontsize=10)
    axes[0].set_xlabel('Number of Targets', fontsize=11)
    axes[0].set_title('A. Targets per Pathway', fontsize=12, fontweight='bold')
    
    for i, v in enumerate(pathway_counts.values):
        axes[0].text(v + 0.1, i, str(v), va='center', fontsize=9)
    
    colors2 = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(pathway_scores)))
    axes[1].barh(range(len(pathway_scores)), pathway_scores.values, color=colors2, edgecolor='black')
    axes[1].set_yticks(range(len(pathway_scores)))
    axes[1].set_yticklabels([p.replace('_', ' ').title() for p in pathway_scores.index], fontsize=10)
    axes[1].set_xlabel('Mean Composite Score', fontsize=11)
    axes[1].set_title('B. Mean Score by Pathway', fontsize=12, fontweight='bold')
    
    for i, v in enumerate(pathway_scores.values):
        axes[1].text(v + 0.01, i, f'{v:.3f}', va='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure4_pathway_heatmap.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: figure4_pathway_heatmap.png")

def figure5_dengue_severity_timeline():
    """Figure 5: Dengue Severity Progression and HDT Opportunities"""
    fig, ax = plt.subplots(figsize=(14, 9))
    
    # Timeline (days)
    x = np.linspace(0, 10, 500)
    
    # Fever/viremia phase
    viremia = 100 * np.exp(-(x - 2)**2 / 2)
    
    # Critical phase (plasma leakage)
    critical = 80 * np.exp(-(x - 5)**2 / 1.5) * (x > 3)
    
    # Recovery
    recovery = 50 * (1 - np.exp(-0.5 * (x - 6))) * (x > 6)
    
    ax.fill_between(x, 0, viremia, alpha=0.3, color='blue', label='Febrile Phase (Viremia)')
    ax.fill_between(x, 0, critical, alpha=0.3, color='red', label='Critical Phase (Plasma Leak)')
    ax.fill_between(x, 0, recovery, alpha=0.3, color='green', label='Recovery Phase')
    ax.plot(x, viremia, 'b-', linewidth=2)
    ax.plot(x, critical, 'r-', linewidth=2)
    ax.plot(x, recovery, 'g-', linewidth=2)
    
    # Phase labels
    ax.annotate('FEVER\nMYALGIA', xy=(2, 85), fontsize=11, fontweight='bold', color='darkblue', ha='center')
    ax.annotate('PLASMA LEAK\nHEMORRHAGE\nSHOCK', xy=(5, 65), fontsize=11, fontweight='bold', color='darkred', ha='center')
    ax.annotate('RECOVERY', xy=(8, 40), fontsize=11, fontweight='bold', color='darkgreen', ha='center')
    
    # HDT interventions
    ax.annotate('', xy=(2, 90), xytext=(2, 105),
                arrowprops=dict(arrowstyle='->', color='purple', lw=2))
    ax.text(2, 108, 'Type I IFN\nAntivirals', ha='center', fontsize=9, color='purple')
    
    ax.annotate('', xy=(4.5, 75), xytext=(4.5, 95),
                arrowprops=dict(arrowstyle='->', color='orange', lw=2))
    ax.text(4.5, 98, 'Anti-VEGF\nAnti-IL6\nComplement block', ha='center', fontsize=9, color='orange')
    
    ax.set_xlabel('Day of Illness', fontsize=12, fontweight='bold')
    ax.set_ylabel('Disease Activity / Immune Response', fontsize=12, fontweight='bold')
    ax.set_title('Dengue Disease Progression and HDT Intervention Windows', fontsize=14, fontweight='bold', pad=15)
    
    ax.axvline(x=3, color='gray', linestyle='--', alpha=0.5)
    ax.axvline(x=7, color='gray', linestyle='--', alpha=0.5)
    ax.text(1.5, 5, 'Febrile', fontsize=9, color='gray', ha='center')
    ax.text(5, 5, 'Critical', fontsize=9, color='gray', ha='center')
    ax.text(8.5, 5, 'Recovery', fontsize=9, color='gray', ha='center')
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 120)
    ax.legend(loc='upper right')
    
    plt.tight_layout(pad=2.0)
    plt.savefig(BASE_DIR / 'outputs' / 'figures' / 'figure5_dengue_timeline.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: figure5_dengue_timeline.png")

if __name__ == '__main__':
    print("Generating figures...")
    print("="*50)
    
    figure1_target_prioritization()
    figure2_compound_distribution()
    figure3_potency_by_target()
    figure4_pathway_heatmap()
    figure5_dengue_severity_timeline()
    
    print("="*50)
    print("All figures generated successfully!")
