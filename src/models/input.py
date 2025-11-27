"""Input models for article generation requests"""

from pydantic import BaseModel, Field


class ArticleRequest(BaseModel):
    """Request model for article generation"""

    topic: str = Field(..., description="Primary topic or keyword for the article")
    target_word_count: int = Field(
        default=1500, ge=500, le=10000, description="Target word count for the article"
    )
    language: str = Field(
        default="en", description="Language preference (ISO 639-1 code)"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "topic": "best productivity tools for remote teams",
                "target_word_count": 1500,
                "language": "en",
            }
        }

