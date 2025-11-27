"""Command line interface for article generation"""

import argparse
import json
import sys
from pathlib import Path

from .service import ArticleGenerationService
from .models.input import ArticleRequest


def generate_article(args):
    """Generate an article from command line"""
    service = ArticleGenerationService(use_mock_serp=True)

    request = ArticleRequest(
        topic=args.topic,
        target_word_count=args.word_count,
        language=args.language,
    )

    print(f"Generating article on: {args.topic}")
    print(f"Target word count: {args.word_count}")
    print("This may take a few minutes...\n")

    try:
        output = service.generate_article(request, validate=True)

        # Print results
        print("=" * 80)
        print("ARTICLE GENERATED SUCCESSFULLY")
        print("=" * 80)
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
            print(f"  Errors: {', '.join(validation['errors'])}")
        if validation['warnings']:
            print(f"  Warnings: {', '.join(validation['warnings'][:3])}")

        # Quality score
        quality = service.score_article(output)
        print(f"\nQuality Score: {quality['overall_score']}/100")

        # Save to file if requested
        if args.output:
            output_path = Path(args.output)
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(output.model_dump(), f, indent=2, default=str)
            print(f"\nArticle saved to: {output_path}")

        # Print article content preview
        if args.preview:
            print("\n" + "=" * 80)
            print("ARTICLE CONTENT PREVIEW")
            print("=" * 80)
            print(output.article.content[:1000] + "...")

    except Exception as e:
        print(f"Error generating article: {e}", file=sys.stderr)
        sys.exit(1)


def create_job(args):
    """Create a job from command line"""
    service = ArticleGenerationService(use_mock_serp=True)

    request = ArticleRequest(
        topic=args.topic,
        target_word_count=args.word_count,
        language=args.language,
    )

    job = service.create_job(request)
    print(f"Job created: {job.job_id}")
    print(f"Status: {job.status}")
    print(f"\nTo process the job, run:")
    print(f"  python -m src.cli process --job-id {job.job_id}")


def process_job(args):
    """Process a job from command line"""
    service = ArticleGenerationService(use_mock_serp=True)

    print(f"Processing job: {args.job_id}")
    print("This may take a few minutes...\n")

    result = service.process_job(args.job_id)

    if result.status == "completed":
        print("Job completed successfully!")
        if result.result:
            print(f"Title: {result.result.article.title}")
            print(f"Word Count: {result.result.article.word_count}")

            if args.output:
                output_path = Path(args.output)
                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(result.result.model_dump(), f, indent=2, default=str)
                print(f"\nArticle saved to: {output_path}")
    else:
        print(f"Job failed: {result.error_message}")
        sys.exit(1)


def get_status(args):
    """Get job status from command line"""
    service = ArticleGenerationService(use_mock_serp=True)

    job = service.get_job_status(args.job_id)
    if not job:
        print(f"Job {args.job_id} not found")
        sys.exit(1)

    print(f"Job ID: {job.job_id}")
    print(f"Status: {job.status}")
    print(f"Topic: {job.request.topic}")
    print(f"Created: {job.created_at}")
    print(f"Updated: {job.updated_at}")
    if job.error_message:
        print(f"Error: {job.error_message}")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(description="SEO Article Generation Platform")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Generate command
    gen_parser = subparsers.add_parser("generate", help="Generate an article")
    gen_parser.add_argument("--topic", required=True, help="Article topic/keyword")
    gen_parser.add_argument(
        "--word-count", type=int, default=1500, help="Target word count"
    )
    gen_parser.add_argument("--language", default="en", help="Language code")
    gen_parser.add_argument("--output", help="Output JSON file path")
    gen_parser.add_argument("--preview", action="store_true", help="Show content preview")
    gen_parser.set_defaults(func=generate_article)

    # Create job command
    job_parser = subparsers.add_parser("create-job", help="Create a new job")
    job_parser.add_argument("--topic", required=True, help="Article topic/keyword")
    job_parser.add_argument(
        "--word-count", type=int, default=1500, help="Target word count"
    )
    job_parser.add_argument("--language", default="en", help="Language code")
    job_parser.set_defaults(func=create_job)

    # Process job command
    process_parser = subparsers.add_parser("process", help="Process a job")
    process_parser.add_argument("--job-id", required=True, help="Job ID")
    process_parser.add_argument("--output", help="Output JSON file path")
    process_parser.set_defaults(func=process_job)

    # Status command
    status_parser = subparsers.add_parser("status", help="Get job status")
    status_parser.add_argument("--job-id", required=True, help="Job ID")
    status_parser.set_defaults(func=get_status)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

