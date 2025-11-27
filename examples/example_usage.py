"""Example usage of the SEO Article Generation Platform"""

from src.service import ArticleGenerationService
from src.models.input import ArticleRequest


def example_synchronous_generation():
    """Example: Generate an article synchronously"""
    print("Example 1: Synchronous Article Generation")
    print("=" * 80)

    # Initialize service
    service = ArticleGenerationService(use_mock_serp=True)

    # Create request
    request = ArticleRequest(
        topic="best productivity tools for remote teams",
        target_word_count=1500,
        language="en",
    )

    # Generate article
    print(f"Generating article on: {request.topic}")
    output = service.generate_article(request, validate=True)

    # Display results
    print(f"\nTitle: {output.article.title}")
    print(f"Word Count: {output.article.word_count}")
    print(f"\nSEO Metadata:")
    print(f"  Title Tag: {output.seo_metadata.title}")
    print(f"  Meta Description: {output.seo_metadata.meta_description}")
    print(f"\nKeyword Analysis:")
    print(f"  Primary Keyword: {output.keyword_analysis.primary_keyword}")
    print(f"  Keyword Density: {output.keyword_analysis.keyword_density}%")
    print(f"  Secondary Keywords: {', '.join(output.keyword_analysis.secondary_keywords[:5])}")

    # Validate
    validation = service.validate_article(output)
    print(f"\nSEO Validation Score: {validation['score']}/100")
    if validation['errors']:
        print(f"  Errors: {validation['errors']}")
    if validation['warnings']:
        print(f"  Warnings: {validation['warnings'][:3]}")

    # Quality score
    quality = service.score_article(output)
    print(f"\nQuality Score: {quality['overall_score']}/100")
    print(f"  Readability: {quality['readability_score']}/100")
    print(f"  Engagement: {quality['engagement_score']}/100")
    print(f"  SEO: {quality['seo_score']}/100")
    print(f"  Structure: {quality['structure_score']}/100")

    print("\n" + "=" * 80)
    return output


def example_job_management():
    """Example: Using job management for async processing"""
    print("\nExample 2: Job Management")
    print("=" * 80)

    # Initialize service
    service = ArticleGenerationService(use_mock_serp=True)

    # Create request
    request = ArticleRequest(
        topic="remote work best practices",
        target_word_count=1200,
        language="en",
    )

    # Create job
    job = service.create_job(request)
    print(f"Created job: {job.job_id}")
    print(f"Status: {job.status}")

    # Check status
    status = service.get_job_status(job.job_id)
    print(f"Current status: {status.status}")

    # Process job (in real scenario, this might be done by a worker)
    print("\nProcessing job...")
    result = service.process_job(job.job_id)

    if result.status == "completed" and result.result:
        print(f"\nJob completed!")
        print(f"Title: {result.result.article.title}")
        print(f"Word Count: {result.result.article.word_count}")
        print(f"Internal Links: {len(result.result.internal_links)}")
        print(f"External References: {len(result.result.external_references)}")
    else:
        print(f"Job failed: {result.error_message}")

    print("=" * 80)


if __name__ == "__main__":
    # Note: These examples require OPENAI_API_KEY to be set in environment
    # For demonstration without API key, the LLM calls will fail
    # In production, ensure OPENAI_API_KEY is set

    try:
        # Example 1: Synchronous generation
        example_synchronous_generation()

        # Example 2: Job management
        example_job_management()

    except Exception as e:
        print(f"\nError: {e}")
        print("\nNote: Make sure OPENAI_API_KEY is set in your environment.")
        print("You can set it by:")
        print("  1. Creating a .env file with: OPENAI_API_KEY=your_key_here")
        print("  2. Or exporting it: export OPENAI_API_KEY=your_key_here")

