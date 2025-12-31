"""
Unit tests for Dengue HDT Pipeline
"""

import pytest
import pandas as pd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))


class TestGeneSignature:
    """Test gene signature validation"""
    
    def test_gene_signature_exists(self):
        path = Path(__file__).parent.parent / 'data' / 'gene_signature.csv'
        assert path.exists(), "Gene signature file not found"
    
    def test_gene_signature_columns(self):
        path = Path(__file__).parent.parent / 'data' / 'gene_signature.csv'
        df = pd.read_csv(path)
        required = ['Gene', 'Symbol', 'Pathway', 'Severity_Relevance', 'Druggability']
        for col in required:
            assert col in df.columns, f"Missing column: {col}"
    
    def test_gene_signature_count(self):
        path = Path(__file__).parent.parent / 'data' / 'gene_signature.csv'
        df = pd.read_csv(path)
        assert len(df) == 55, f"Expected 55 genes, got {len(df)}"
    
    def test_valid_pathways(self):
        path = Path(__file__).parent.parent / 'data' / 'gene_signature.csv'
        df = pd.read_csv(path)
        valid_pathways = {
            'vascular_leak', 'cytokine_storm', 'coagulation', 'complement',
            'type_i_ifn', 'inflammasome', 'endothelial', 'signaling',
            'pattern_recognition', 'antibody_response'
        }
        for pathway in df['Pathway'].unique():
            assert pathway in valid_pathways, f"Invalid pathway: {pathway}"


class TestPipelineOutputs:
    """Test pipeline outputs"""
    
    def test_targets_ranked_exists(self):
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'targets_ranked.csv'
        assert path.exists(), "targets_ranked.csv not found"
    
    def test_compounds_ranked_exists(self):
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'compounds_ranked.csv'
        assert path.exists(), "compounds_ranked.csv not found"
    
    def test_scores_valid_range(self):
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'targets_ranked.csv'
        df = pd.read_csv(path)
        assert (df['Composite_Score'] >= 0).all()
        assert (df['Composite_Score'] <= 1).all()
    
    def test_vegf_top_ranked(self):
        """VEGFA should be among top 5 targets for dengue"""
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'targets_ranked.csv'
        df = pd.read_csv(path)
        top5 = df.head(5)['Symbol'].tolist()
        assert 'VEGFA' in top5, "VEGFA should be top-ranked for vascular leak"


class TestFigures:
    """Test figure generation"""
    
    @pytest.mark.parametrize("figure_name", [
        "figure1_target_prioritization.png",
        "figure2_compound_distribution.png",
        "figure3_target_potency.png",
        "figure4_pathway_heatmap.png",
        "figure5_dengue_timeline.png",
    ])
    def test_figure_exists(self, figure_name):
        path = Path(__file__).parent.parent / 'outputs' / 'figures' / figure_name
        assert path.exists(), f"Figure not found: {figure_name}"
    
    @pytest.mark.parametrize("figure_name", [
        "figure1_target_prioritization.png",
        "figure2_compound_distribution.png",
        "figure3_target_potency.png",
        "figure4_pathway_heatmap.png",
        "figure5_dengue_timeline.png",
    ])
    def test_figure_size(self, figure_name):
        path = Path(__file__).parent.parent / 'outputs' / 'figures' / figure_name
        assert path.stat().st_size > 10000, f"Figure too small: {figure_name}"


class TestCompounds:
    """Test compound data"""
    
    def test_fda_approved_count(self):
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'compounds_ranked.csv'
        df = pd.read_csv(path)
        fda_count = len(df[df['Phase'] == 4])
        assert fda_count >= 20, f"Expected ≥20 FDA-approved, got {fda_count}"
    
    def test_potency_range(self):
        path = Path(__file__).parent.parent / 'outputs' / 'tables' / 'compounds_ranked.csv'
        df = pd.read_csv(path)
        assert (df['pChEMBL'] >= 5).all(), "Some compounds below potency threshold"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
