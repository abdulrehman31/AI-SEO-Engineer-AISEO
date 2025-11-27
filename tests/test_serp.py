"""Tests for SERP analysis"""

import pytest
from src.serp.analyzer import SERPAnalyzer
from src.serp.mock_data import MockSERPProvider


def test_mock_serp_provider():
    """Test mock SERP data generation"""
    provider = MockSERPProvider()
    results = provider.generate_mock_results("productivity tools")

    assert len(results) == 10
    assert all(r.rank == i + 1 for i, r in enumerate(results))
    assert all(r.url for r in results)
    assert all(r.title for r in results)
    assert all(r.snippet for r in results)


def test_serp_analyzer():
    """Test SERP analysis"""
    analyzer = SERPAnalyzer(use_mock=True)
    analysis = analyzer.analyze_serp("productivity tools")

    assert "common_themes" in analysis
    assert "content_types" in analysis
    assert "keywords" in analysis
    assert "questions" in analysis
    assert "serp_results" in analysis
    assert len(analysis["serp_results"]) == 10
    assert len(analysis["common_themes"]) > 0
    assert len(analysis["content_types"]) > 0


def test_serp_analysis_structure():
    """Test SERP analysis structure"""
    analyzer = SERPAnalyzer(use_mock=True)
    analysis = analyzer.analyze_serp("best remote work tools")

    # Check that themes are extracted
    assert isinstance(analysis["common_themes"], list)
    assert len(analysis["common_themes"]) <= 8

    # Check that keywords are extracted
    assert isinstance(analysis["keywords"], list)
    assert len(analysis["keywords"]) <= 10

    # Check that questions are extracted
    assert isinstance(analysis["questions"], list)
    assert len(analysis["questions"]) <= 5

