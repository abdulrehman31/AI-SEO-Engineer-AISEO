"""Tests for SEO validation and quality scoring"""

import pytest
from src.models.output import (
    Article,
    ArticleOutput,
    SEOMetadata,
    KeywordAnalysis,
    InternalLink,
    ExternalReference,
    StructuredData,
)
from src.validation.seo_validator import SEOValidator
from src.validation.quality_scorer import QualityScorer


@pytest.fixture
def sample_article_output():
    """Create a sample article output for testing"""
    article = Article(
        title="Best Productivity Tools for Remote Teams",
        content="<h1>Best Productivity Tools for Remote Teams</h1><p>Productivity tools are essential for remote teams. This article covers the best productivity tools available.</p><h2>Introduction</h2><p>Remote work has become increasingly popular, and productivity tools help teams collaborate effectively.</p><h2>Top Tools</h2><h3>Communication Tools</h3><p>Slack and Microsoft Teams are popular options.</p><h3>Project Management</h3><p>Trello and Asana help teams stay organized.</p>",
        word_count=1500,
        headings=["Introduction", "Top Tools", "Communication Tools", "Project Management"],
    )

    seo_metadata = SEOMetadata(
        title="Best Productivity Tools for Remote Teams: Complete Guide 2025",
        meta_description="Discover the best productivity tools for remote teams. Expert reviews, comparisons, and recommendations to boost your team's efficiency.",
    )

    keyword_analysis = KeywordAnalysis(
        primary_keyword="productivity tools",
        secondary_keywords=["remote", "teams", "collaboration", "efficiency", "work"],
        keyword_density=1.5,
    )

    internal_links = [
        InternalLink(
            anchor_text="remote work best practices",
            suggested_target="/remote-work-guide",
            context="In the introduction section",
        ),
        InternalLink(
            anchor_text="team collaboration strategies",
            suggested_target="/collaboration-guide",
            context="In the communication tools section",
        ),
        InternalLink(
            anchor_text="project management tips",
            suggested_target="/project-management",
            context="In the project management section",
        ),
    ]

    external_refs = [
        ExternalReference(
            title="Remote Work Statistics 2025",
            url="https://example.com/remote-work-stats",
            description="Comprehensive statistics on remote work adoption",
            placement_context="In the introduction",
        ),
        ExternalReference(
            title="Productivity Tools Industry Report",
            url="https://example.com/productivity-report",
            description="Industry analysis of productivity tools market",
            placement_context="In the conclusion",
        ),
    ]

    structured_data = StructuredData(
        headline="Best Productivity Tools for Remote Teams",
        description="Complete guide to productivity tools for remote teams",
        date_published="2025-01-01T00:00:00",
        date_modified="2025-01-01T00:00:00",
    )

    return ArticleOutput(
        article=article,
        seo_metadata=seo_metadata,
        keyword_analysis=keyword_analysis,
        structured_data=structured_data,
        internal_links=internal_links,
        external_references=external_refs,
    )


def test_seo_validator(sample_article_output):
    """Test SEO validation"""
    validator = SEOValidator()
    result = validator.validate(sample_article_output)

    assert "is_valid" in result
    assert "errors" in result
    assert "warnings" in result
    assert "score" in result
    assert 0 <= result["score"] <= 100


def test_seo_validator_title_check(sample_article_output):
    """Test title validation"""
    validator = SEOValidator()

    # Test too short title
    sample_article_output.seo_metadata.title = "Short"
    result = validator.validate(sample_article_output)
    assert len(result["errors"]) > 0

    # Test too long title
    sample_article_output.seo_metadata.title = "A" * 100
    result = validator.validate(sample_article_output)
    assert len(result["warnings"]) > 0


def test_seo_validator_keyword_check(sample_article_output):
    """Test keyword validation"""
    validator = SEOValidator()

    # Test missing keyword in title
    sample_article_output.seo_metadata.title = "Complete Guide to Tools"
    result = validator.validate(sample_article_output)
    # Should have error about missing keyword
    assert any("keyword" in error.lower() for error in result["errors"])


def test_quality_scorer(sample_article_output):
    """Test quality scoring"""
    scorer = QualityScorer()
    result = scorer.score(sample_article_output)

    assert "overall_score" in result
    assert "readability_score" in result
    assert "engagement_score" in result
    assert "seo_score" in result
    assert "structure_score" in result
    assert "recommendations" in result
    assert 0 <= result["overall_score"] <= 100


def test_quality_scorer_scores(sample_article_output):
    """Test individual quality score components"""
    scorer = QualityScorer()
    result = scorer.score(sample_article_output)

    assert 0 <= result["readability_score"] <= 100
    assert 0 <= result["engagement_score"] <= 100
    assert 0 <= result["seo_score"] <= 100
    assert 0 <= result["structure_score"] <= 100

