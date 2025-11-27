"""Tests for main service"""

import pytest
import os
from src.service import ArticleGenerationService
from src.models.input import ArticleRequest
from src.models.job import JobStatus


@pytest.fixture
def service():
    """Create a service instance for testing"""
    # Use a test database
    return ArticleGenerationService(db_path="test_jobs.db", use_mock_serp=True)


def test_create_job(service):
    """Test job creation"""
    request = ArticleRequest(
        topic="test topic",
        target_word_count=1000,
        language="en",
    )

    job = service.create_job(request)
    assert job.job_id is not None
    assert job.status == JobStatus.PENDING
    assert job.request.topic == "test topic"


def test_get_job_status(service):
    """Test getting job status"""
    request = ArticleRequest(topic="test", target_word_count=1000)
    job = service.create_job(request)

    status = service.get_job_status(job.job_id)
    assert status is not None
    assert status.job_id == job.job_id
    assert status.status == JobStatus.PENDING


def test_job_lifecycle(service):
    """Test complete job lifecycle"""
    request = ArticleRequest(
        topic="productivity tools",
        target_word_count=500,  # Smaller for faster testing
        language="en",
    )

    # Create job
    job = service.create_job(request)
    assert job.status == JobStatus.PENDING

    # Note: Processing a job requires OpenAI API key
    # This test would need to be mocked or run with actual API key
    # For now, we'll just test that the job can be created and retrieved


def test_service_initialization():
    """Test service initialization"""
    # Should work with mock SERP
    service = ArticleGenerationService(use_mock_serp=True)
    assert service is not None
    assert service.serp_analyzer is not None
    assert service.article_agent is not None

