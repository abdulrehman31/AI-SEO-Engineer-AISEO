"""Tests for data models"""

import pytest
from datetime import datetime
from src.models.input import ArticleRequest
from src.models.output import (
    Article,
    ArticleOutput,
    SEOMetadata,
    KeywordAnalysis,
    InternalLink,
    ExternalReference,
    StructuredData,
)
from src.models.job import Job, JobStatus, JobResult


def test_article_request():
    """Test ArticleRequest model"""
    request = ArticleRequest(
        topic="test topic",
        target_word_count=1500,
        language="en",
    )

    assert request.topic == "test topic"
    assert request.target_word_count == 1500
    assert request.language == "en"


def test_article_request_validation():
    """Test ArticleRequest validation"""
    # Should fail with word count too low
    with pytest.raises(Exception):
        ArticleRequest(topic="test", target_word_count=100)

    # Should fail with word count too high
    with pytest.raises(Exception):
        ArticleRequest(topic="test", target_word_count=20000)


def test_seo_metadata():
    """Test SEOMetadata model"""
    metadata = SEOMetadata(
        title="Test Title",
        meta_description="Test description",
    )

    assert metadata.title == "Test Title"
    assert metadata.meta_description == "Test description"


def test_keyword_analysis():
    """Test KeywordAnalysis model"""
    analysis = KeywordAnalysis(
        primary_keyword="test",
        secondary_keywords=["keyword1", "keyword2"],
        keyword_density=1.5,
    )

    assert analysis.primary_keyword == "test"
    assert len(analysis.secondary_keywords) == 2
    assert analysis.keyword_density == 1.5


def test_internal_link():
    """Test InternalLink model"""
    link = InternalLink(
        anchor_text="Click here",
        suggested_target="/target",
        context="In the introduction",
    )

    assert link.anchor_text == "Click here"
    assert link.suggested_target == "/target"
    assert link.context == "In the introduction"


def test_external_reference():
    """Test ExternalReference model"""
    ref = ExternalReference(
        title="Test Reference",
        url="https://example.com",
        description="Test description",
        placement_context="In the conclusion",
    )

    assert ref.title == "Test Reference"
    assert ref.url == "https://example.com"


def test_article():
    """Test Article model"""
    article = Article(
        title="Test Article",
        content="<h1>Test</h1><p>Content</p>",
        word_count=100,
        headings=["Section 1", "Section 2"],
    )

    assert article.title == "Test Article"
    assert article.word_count == 100
    assert len(article.headings) == 2


def test_job_status():
    """Test JobStatus enum"""
    assert JobStatus.PENDING == "pending"
    assert JobStatus.RUNNING == "running"
    assert JobStatus.COMPLETED == "completed"
    assert JobStatus.FAILED == "failed"

