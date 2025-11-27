# Quick Start Guide

Get up and running with the SEO Article Generation Platform in minutes.

## Setup (5 minutes)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up OpenAI API key:**
   Create a `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

3. **Verify installation:**
   ```bash
   python -c "from src.service import ArticleGenerationService; print('✓ Setup complete')"
   ```

## Generate Your First Article (2 minutes)

### Option 1: Command Line (Easiest)

```bash
python -m src.cli generate \
  --topic "best productivity tools for remote teams" \
  --word-count 1500 \
  --output my_article.json \
  --preview
```

### Option 2: Python Script

```python
from src.service import ArticleGenerationService
from src.models.input import ArticleRequest

service = ArticleGenerationService(use_mock_serp=True)

request = ArticleRequest(
    topic="best productivity tools for remote teams",
    target_word_count=1500
)

result = service.generate_article(request)

print(f"Title: {result.article.title}")
print(f"Word Count: {result.article.word_count}")
print(f"\nSEO Score: {service.validate_article(result)['score']}/100")
```

## What You Get

Each generated article includes:

✅ **Full article content** with proper HTML heading structure (H1, H2, H3)  
✅ **SEO metadata** (title tag, meta description)  
✅ **Keyword analysis** (primary keyword, secondary keywords, density)  
✅ **Internal linking suggestions** (3-5 links with anchor text and placement)  
✅ **External references** (2-4 authoritative sources)  
✅ **Structured data** (JSON-LD format)  
✅ **SEO validation** (score and recommendations)  
✅ **Quality scoring** (readability, engagement, structure metrics)

## Example Output

See `examples/example_output.json` for a complete example of the output structure.

## Next Steps

- Read `DESIGN_DECISIONS.md` to understand the architecture
- Check `examples/example_usage.py` for more advanced usage
- Run tests: `pytest tests/`
- Explore the CLI: `python -m src.cli --help`

## Troubleshooting

**Error: "OpenAI API key not found"**
- Make sure `.env` file exists in project root
- Verify `OPENAI_API_KEY` is set correctly
- Restart your terminal/IDE after creating `.env`

**Error: "Module not found"**
- Make sure you're in the project root directory
- Verify all dependencies are installed: `pip install -r requirements.txt`

**Article generation is slow**
- This is normal - generating quality content takes 1-3 minutes
- The system makes multiple LLM API calls for research, outline, and content
- Consider using job management for async processing

## Need Help?

- Check the main `README.md` for detailed documentation
- Review `DESIGN_DECISIONS.md` for architecture details
- Run tests to verify your setup: `pytest tests/`

