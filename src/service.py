"""Main service layer for article generation"""

from typing import Optional
import traceback

from .models.input import ArticleRequest
from .models.output import ArticleOutput
from .models.job import Job, JobStatus, JobResult
from .serp.analyzer import SERPAnalyzer
from .agent.llm_client import LLMClient
from .agent.article_agent import ArticleAgent
from .jobs.manager import JobManager
from .validation.seo_validator import SEOValidator
from .validation.quality_scorer import QualityScorer


class ArticleGenerationService:
    """Main service for article generation"""

    def __init__(self, db_path: str = "jobs.db", use_mock_serp: bool = True):
        """
        Initialize article generation service.

        Args:
            db_path: Path to job database
            use_mock_serp: Whether to use mock SERP data
        """
        self.job_manager = JobManager(db_path)
        self.serp_analyzer = SERPAnalyzer(use_mock=use_mock_serp)
        self.llm_client = LLMClient()
        self.article_agent = ArticleAgent(self.llm_client, self.serp_analyzer)
        self.seo_validator = SEOValidator()
        self.quality_scorer = QualityScorer()

    def generate_article(
        self, request: ArticleRequest, validate: bool = True
    ) -> ArticleOutput:
        """
        Generate an article synchronously.

        Args:
            request: Article generation request
            validate: Whether to validate SEO criteria

        Returns:
            Generated article output
        """
        # Generate article
        output = self.article_agent.generate_article(request)

        # Validate if requested
        if validate:
            validation_result = self.seo_validator.validate(output)
            if not validation_result["is_valid"]:
                # Log errors but don't fail - return output with warnings
                print(f"SEO Validation Errors: {validation_result['errors']}")
                print(f"SEO Validation Warnings: {validation_result['warnings']}")

        return output

    def create_job(self, request: ArticleRequest) -> Job:
        """
        Create a new article generation job.

        Args:
            request: Article generation request

        Returns:
            Created job
        """
        return self.job_manager.create_job(request)

    def process_job(self, job_id: str) -> JobResult:
        """
        Process a job (generate article).

        Args:
            job_id: Job identifier

        Returns:
            Job result
        """
        job = self.job_manager.get_job(job_id)
        if not job:
            raise ValueError(f"Job {job_id} not found")

        try:
            # Update status to running
            self.job_manager.update_job_status(
                job_id, JobStatus.RUNNING, progress={"step": "analyzing_serp"}
            )

            # Generate article
            output = self.article_agent.generate_article(job.request)

            # Validate
            validation_result = self.seo_validator.validate(output)
            quality_result = self.quality_scorer.score(output)

            # Save result
            self.job_manager.save_job_result(job_id, output)

            # Update progress with validation results
            self.job_manager.update_job_status(
                job_id,
                JobStatus.COMPLETED,
                progress={
                    "step": "completed",
                    "seo_score": validation_result["score"],
                    "quality_score": quality_result["overall_score"],
                },
            )

            return JobResult(
                job_id=job_id,
                status=JobStatus.COMPLETED,
                result=output,
            )

        except Exception as e:
            error_message = f"{str(e)}\n{traceback.format_exc()}"
            self.job_manager.update_job_status(
                job_id, JobStatus.FAILED, error_message=error_message
            )
            return JobResult(
                job_id=job_id,
                status=JobStatus.FAILED,
                error_message=error_message,
            )

    def get_job_status(self, job_id: str) -> Optional[Job]:
        """
        Get job status.

        Args:
            job_id: Job identifier

        Returns:
            Job with current status
        """
        return self.job_manager.get_job_status(job_id)

    def get_job_result(self, job_id: str) -> Optional[JobResult]:
        """
        Get job result.

        Args:
            job_id: Job identifier

        Returns:
            Job result if available
        """
        return self.job_manager.get_job_result(job_id)

    def validate_article(self, output: ArticleOutput) -> dict:
        """
        Validate an article against SEO criteria.

        Args:
            output: Article output to validate

        Returns:
            Validation results
        """
        return self.seo_validator.validate(output)

    def score_article(self, output: ArticleOutput) -> dict:
        """
        Score article quality.

        Args:
            output: Article output to score

        Returns:
            Quality score results
        """
        return self.quality_scorer.score(output)

