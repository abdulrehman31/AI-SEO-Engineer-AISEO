# SEO Article Generation Platform

An intelligent agent-based system that generates SEO-optimized articles by analyzing search engine results and producing high-quality, keyword-optimized content.

## Features

- **SERP Analysis**: Analyzes top 10 search results to understand competitive landscape
- **Intelligent Content Generation**: Creates structured outlines and full articles based on search intent
- **SEO Optimization**: Generates articles with proper heading hierarchy, metadata, and keyword optimization
- **Job Management**: Persistent job tracking with status updates and resume capability
- **Quality Validation**: SEO criteria validation and content quality scoring
- **Internal & External Linking**: Suggests relevant internal links and authoritative external references

## Architecture

The system is built with a modular architecture:

- **Models**: Pydantic models for type-safe data structures
- **SERP Analysis**: Module for fetching and analyzing search results
- **Article Agent**: Core agent that orchestrates research, outline generation, and content creation
- **Job Manager**: Handles job persistence, status tracking, and resume capability
- **SEO Validator**: Validates generated content against SEO best practices

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   - Create a `.env` file in the project root
   - Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
   - Get your API key from: https://platform.openai.com/api-keys

## Usage

### Prerequisites

1. Python 3.8 or higher
2. OpenAI API key (set as environment variable `OPENAI_API_KEY`)

### Basic Usage

```python
from src.service import ArticleGenerationService
from src.models.input import ArticleRequest

# Initialize service
service = ArticleGenerationService(use_mock_serp=True)

# Create request
request = ArticleRequest(
    topic="best productivity tools for remote teams",
    target_word_count=1500,
    language="en"
)

# Generate article
result = service.generate_article(request, validate=True)

# Access results
print(result.article.title)
print(result.article.content)
print(result.seo_metadata.title)
print(result.keyword_analysis.primary_keyword)
```

See `examples/example_usage.py` for more detailed examples.

### Using Job Management

```python
from src.service import ArticleGenerationService

service = ArticleGenerationService()

# Create a job
job = service.create_job(
    topic="best productivity tools for remote teams",
    target_word_count=1500,
    language="en"
)

# Check job status
status = service.get_job_status(job.job_id)

# Get completed article
if status.status == "completed":
    article = service.get_job_result(job.job_id)
```

### Command Line Interface

Generate an article directly:
```bash
python -m src.cli generate --topic "best productivity tools for remote teams" --word-count 1500 --output article.json
```

Create and process a job:
```bash
# Create a job
python -m src.cli create-job --topic "remote work best practices" --word-count 1500

# Process the job (use the job_id from previous command)
python -m src.cli process --job-id <job_id> --output article.json

# Check job status
python -m src.cli status --job-id <job_id>
```

## Project Structure

```
.
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── input.py          # Input request models
│   │   ├── output.py         # Output article models
│   │   └── job.py            # Job tracking models
│   ├── serp/
│   │   ├── __init__.py
│   │   ├── analyzer.py       # SERP analysis logic
│   │   └── mock_data.py      # Mock SERP data generator
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── article_agent.py  # Main article generation agent
│   │   └── llm_client.py     # LLM integration
│   ├── jobs/
│   │   ├── __init__.py
│   │   ├── manager.py        # Job management and persistence
│   │   └── database.py       # Database models
│   ├── validation/
│   │   ├── __init__.py
│   │   ├── seo_validator.py # SEO criteria validation
│   │   └── quality_scorer.py # Content quality scoring
│   ├── service.py            # Main service layer
│   └── cli.py                # Command line interface
├── tests/
│   ├── __init__.py
│   ├── test_serp.py
│   ├── test_agent.py
│   ├── test_validation.py
│   └── test_service.py
├── examples/
│   └── example_output.json   # Example generated article
├── requirements.txt
└── README.md
```

## Design Decisions

### 1. Agent-Based Architecture
The system uses an agent pattern where a central `ArticleAgent` orchestrates multiple steps:
- SERP analysis
- Outline generation
- Content creation
- SEO optimization

This allows for clear separation of concerns and makes the system extensible.

### 2. Job Persistence
Jobs are persisted to SQLite database, allowing:
- Status tracking (pending, running, completed, failed)
- Resume capability if the process crashes
- Historical tracking of generated articles

### 3. Mock SERP Data
The system includes a realistic mock SERP data generator for development and testing. In production, this would integrate with services like SerpAPI or DataForSEO.

### 4. Structured Data Models
All data structures use Pydantic models for:
- Type safety
- Validation
- Serialization
- Documentation

### 5. SEO Validation
The system validates generated content against SEO best practices:
- Primary keyword in title and introduction
- Proper heading hierarchy
- Word count compliance
- Keyword density checks

## Testing

Run tests with:
```bash
pytest tests/
```

## Example Output

See `examples/example_output.json` for a complete example of generated article output.

## License

MIT

