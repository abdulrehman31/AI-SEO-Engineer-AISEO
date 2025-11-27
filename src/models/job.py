"""Job tracking models"""

from datetime import datetime
from typing import Optional
from enum import Enum
from pydantic import BaseModel, Field

from .input import ArticleRequest
from .output import ArticleOutput


class JobStatus(str, Enum):
    """Job status enumeration"""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Job(BaseModel):
    """Job model for tracking article generation"""

    job_id: str = Field(..., description="Unique job identifier")
    request: ArticleRequest = Field(..., description="Original request")
    status: JobStatus = Field(default=JobStatus.PENDING, description="Current job status")
    created_at: datetime = Field(default_factory=datetime.now, description="Job creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")
    error_message: Optional[str] = Field(
        default=None, description="Error message if job failed"
    )
    progress: dict = Field(
        default_factory=dict, description="Progress tracking information"
    )


class JobResult(BaseModel):
    """Job result containing the generated article"""

    job_id: str = Field(..., description="Job identifier")
    status: JobStatus = Field(..., description="Final job status")
    result: Optional[ArticleOutput] = Field(
        default=None, description="Generated article output"
    )
    completed_at: Optional[datetime] = Field(
        default=None, description="Completion timestamp"
    )
    error_message: Optional[str] = Field(
        default=None, description="Error message if failed"
    )

