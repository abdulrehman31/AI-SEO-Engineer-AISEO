"""Job management and persistence"""

import json
import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session

from ..models.input import ArticleRequest
from ..models.output import ArticleOutput
from ..models.job import Job, JobStatus, JobResult
from .database import JobModel, get_db_session


class JobManager:
    """Manages job lifecycle and persistence"""

    def __init__(self, db_path: str = "jobs.db"):
        """
        Initialize job manager.

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path

    def create_job(self, request: ArticleRequest) -> Job:
        """
        Create a new job.

        Args:
            request: Article generation request

        Returns:
            Created job
        """
        job_id = str(uuid.uuid4())
        session = get_db_session(self.db_path)

        try:
            job_model = JobModel(
                job_id=job_id,
                topic=request.topic,
                target_word_count=request.target_word_count,
                language=request.language,
                status=JobStatus.PENDING.value,
                progress=json.dumps({"step": "created"}),
            )
            session.add(job_model)
            session.commit()

            return Job(
                job_id=job_id,
                request=request,
                status=JobStatus.PENDING,
                progress={"step": "created"},
            )
        finally:
            session.close()

    def update_job_status(
        self,
        job_id: str,
        status: JobStatus,
        error_message: Optional[str] = None,
        progress: Optional[dict] = None,
    ) -> None:
        """
        Update job status.

        Args:
            job_id: Job identifier
            status: New status
            error_message: Optional error message
            progress: Optional progress information
        """
        session = get_db_session(self.db_path)

        try:
            job_model = session.query(JobModel).filter_by(job_id=job_id).first()
            if job_model:
                job_model.status = status.value
                job_model.updated_at = datetime.now()
                if error_message:
                    job_model.error_message = error_message
                if progress:
                    job_model.progress = json.dumps(progress)
                session.commit()
        finally:
            session.close()

    def save_job_result(self, job_id: str, result: ArticleOutput) -> None:
        """
        Save job result.

        Args:
            job_id: Job identifier
            result: Generated article output
        """
        session = get_db_session(self.db_path)

        try:
            job_model = session.query(JobModel).filter_by(job_id=job_id).first()
            if job_model:
                job_model.result = result.model_dump_json()
                job_model.status = JobStatus.COMPLETED.value
                job_model.updated_at = datetime.now()
                session.commit()
        finally:
            session.close()

    def get_job(self, job_id: str) -> Optional[Job]:
        """
        Get job by ID.

        Args:
            job_id: Job identifier

        Returns:
            Job if found, None otherwise
        """
        session = get_db_session(self.db_path)

        try:
            job_model = session.query(JobModel).filter_by(job_id=job_id).first()
            if not job_model:
                return None

            request = ArticleRequest(
                topic=job_model.topic,
                target_word_count=job_model.target_word_count,
                language=job_model.language,
            )

            progress = {}
            if job_model.progress:
                try:
                    progress = json.loads(job_model.progress)
                except:
                    pass

            return Job(
                job_id=job_model.job_id,
                request=request,
                status=JobStatus(job_model.status),
                created_at=job_model.created_at,
                updated_at=job_model.updated_at,
                error_message=job_model.error_message,
                progress=progress,
            )
        finally:
            session.close()

    def get_job_result(self, job_id: str) -> Optional[JobResult]:
        """
        Get job result.

        Args:
            job_id: Job identifier

        Returns:
            Job result if found, None otherwise
        """
        session = get_db_session(self.db_path)

        try:
            job_model = session.query(JobModel).filter_by(job_id=job_id).first()
            if not job_model:
                return None

            status = JobStatus(job_model.status)
            result = None

            if job_model.result and status == JobStatus.COMPLETED:
                try:
                    result_data = json.loads(job_model.result)
                    result = ArticleOutput(**result_data)
                except Exception as e:
                    # If parsing fails, return None for result
                    pass

            return JobResult(
                job_id=job_id,
                status=status,
                result=result,
                completed_at=job_model.updated_at if status == JobStatus.COMPLETED else None,
                error_message=job_model.error_message,
            )
        finally:
            session.close()

    def get_job_status(self, job_id: str) -> Optional[Job]:
        """
        Get job status.

        Args:
            job_id: Job identifier

        Returns:
            Job with current status
        """
        return self.get_job(job_id)

