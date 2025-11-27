"""Output models for generated articles"""

from typing import List, Optional
from pydantic import BaseModel, Field


class SEOMetadata(BaseModel):
    """SEO metadata for the article"""

    title: str = Field(..., description="SEO-optimized title tag (50-60 characters)")
    meta_description: str = Field(
        ..., description="Meta description (150-160 characters)"
    )


class KeywordAnalysis(BaseModel):
    """Keyword analysis results"""

    primary_keyword: str = Field(..., description="Primary target keyword")
    secondary_keywords: List[str] = Field(
        default_factory=list, description="Secondary keywords identified"
    )
    keyword_density: float = Field(
        ..., ge=0, le=100, description="Primary keyword density percentage"
    )


class InternalLink(BaseModel):
    """Internal linking suggestion"""

    anchor_text: str = Field(..., description="Anchor text for the link")
    suggested_target: str = Field(
        ..., description="Suggested target page or topic"
    )
    context: str = Field(
        ..., description="Context for where this link should be placed"
    )


class ExternalReference(BaseModel):
    """External reference to authoritative source"""

    title: str = Field(..., description="Title of the reference")
    url: str = Field(..., description="URL of the reference")
    description: str = Field(..., description="Description of the reference")
    placement_context: str = Field(
        ..., description="Where in the article this reference should be cited"
    )


class StructuredData(BaseModel):
    """Structured data for SEO (JSON-LD format)"""

    article_type: str = Field(default="Article", description="Type of structured data")
    headline: str = Field(..., description="Article headline")
    author: str = Field(default="Content Team", description="Article author")
    date_published: str = Field(..., description="Publication date (ISO format)")
    date_modified: str = Field(..., description="Last modified date (ISO format)")
    description: str = Field(..., description="Article description")


class Article(BaseModel):
    """Generated article content"""

    title: str = Field(..., description="Article title (H1)")
    content: str = Field(..., description="Full article content with HTML headings")
    word_count: int = Field(..., description="Actual word count of the article")
    headings: List[str] = Field(
        default_factory=list, description="List of all headings (H2, H3) in order"
    )


class ArticleOutput(BaseModel):
    """Complete article generation output"""

    article: Article = Field(..., description="Generated article")
    seo_metadata: SEOMetadata = Field(..., description="SEO metadata")
    keyword_analysis: KeywordAnalysis = Field(..., description="Keyword analysis")
    structured_data: StructuredData = Field(..., description="Structured data")
    internal_links: List[InternalLink] = Field(
        ..., min_length=3, max_length=5, description="Internal linking suggestions"
    )
    external_references: List[ExternalReference] = Field(
        ..., min_length=2, max_length=4, description="External authoritative references"
    )

