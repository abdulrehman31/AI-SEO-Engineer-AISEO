"""Data models for the article generation system"""

from .input import ArticleRequest
from .output import (
    Article,
    ArticleOutput,
    SEOMetadata,
    KeywordAnalysis,
    InternalLink,
    ExternalReference,
    StructuredData,
)
from .job import JobStatus, Job, JobResult

__all__ = [
    "ArticleRequest",
    "Article",
    "ArticleOutput",
    "SEOMetadata",
    "KeywordAnalysis",
    "InternalLink",
    "ExternalReference",
    "StructuredData",
    "JobStatus",
    "Job",
    "JobResult",
]

