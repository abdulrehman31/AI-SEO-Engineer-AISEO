"""Main article generation agent"""

import json
from datetime import datetime
from typing import Dict, List

from ..models.input import ArticleRequest
from ..models.output import (
    Article,
    ArticleOutput,
    SEOMetadata,
    KeywordAnalysis,
    InternalLink,
    ExternalReference,
    StructuredData,
)
from ..serp.analyzer import SERPAnalyzer
from .llm_client import LLMClient


class ArticleAgent:
    """Agent that orchestrates article generation"""

    def __init__(self, llm_client: LLMClient, serp_analyzer: SERPAnalyzer):
        """
        Initialize article agent.

        Args:
            llm_client: LLM client for content generation
            serp_analyzer: SERP analyzer for competitive research
        """
        self.llm_client = llm_client
        self.serp_analyzer = serp_analyzer

    def generate_article(self, request: ArticleRequest) -> ArticleOutput:
        """
        Generate a complete SEO-optimized article.

        Args:
            request: Article generation request

        Returns:
            Complete article output
        """
        # Step 1: Analyze SERP
        serp_analysis = self.serp_analyzer.analyze_serp(request.topic)

        # Step 2: Generate outline
        outline = self._generate_outline(request, serp_analysis)

        # Step 3: Generate article content
        article_content = self._generate_content(request, outline, serp_analysis)

        # Step 4: Generate SEO metadata
        seo_metadata = self._generate_seo_metadata(request, article_content)

        # Step 5: Analyze keywords
        keyword_analysis = self._analyze_keywords(request, article_content)

        # Step 6: Generate internal links
        internal_links = self._generate_internal_links(article_content, request.topic)

        # Step 7: Generate external references
        external_refs = self._generate_external_references(
            article_content, request.topic, serp_analysis
        )

        # Step 8: Generate structured data
        structured_data = self._generate_structured_data(
            seo_metadata, article_content
        )

        # Step 9: Extract headings
        headings = self._extract_headings(article_content)

        # Step 10: Count words
        word_count = self._count_words(article_content)

        article = Article(
            title=seo_metadata.title,
            content=article_content,
            word_count=word_count,
            headings=headings,
        )

        return ArticleOutput(
            article=article,
            seo_metadata=seo_metadata,
            keyword_analysis=keyword_analysis,
            structured_data=structured_data,
            internal_links=internal_links,
            external_references=external_refs,
        )

    def _generate_outline(
        self, request: ArticleRequest, serp_analysis: Dict
    ) -> Dict:
        """Generate article outline based on SERP analysis"""
        system_prompt = """You are an expert SEO content strategist. Your task is to create a comprehensive article outline that addresses search intent and covers topics that successful competitors are covering."""

        prompt = f"""Based on the following SERP analysis, create a detailed article outline for a topic: "{request.topic}"

SERP Analysis:
- Common themes: {', '.join(serp_analysis['common_themes'][:5])}
- Content types ranking: {', '.join(serp_analysis['content_types'])}
- Secondary keywords: {', '.join(serp_analysis['keywords'][:5])}
- Common questions: {', '.join(serp_analysis['questions'][:3])}

Target word count: {request.target_word_count}

Create an outline with:
1. Main sections (H2 headings) - 4-6 sections
2. Subsections (H3 headings) for each main section - 2-3 per section
3. Brief description of what each section should cover

Respond in JSON format:
{{
  "sections": [
    {{
      "h2": "Section Title",
      "description": "What this section covers",
      "subsections": [
        {{"h3": "Subsection Title", "description": "Content focus"}}
      ]
    }}
  ]
}}"""

        response = self.llm_client.generate_structured(prompt, system_prompt)
        return response if isinstance(response, dict) else {"sections": []}

    def _generate_content(
        self, request: ArticleRequest, outline: Dict, serp_analysis: Dict
    ) -> str:
        """Generate full article content"""
        system_prompt = """You are an expert content writer specializing in SEO-optimized articles. Write engaging, natural-sounding content that follows SEO best practices without sounding robotic. Use proper HTML heading tags (H1, H2, H3) and write in a conversational yet authoritative tone."""

        outline_text = self._format_outline(outline)

        prompt = f"""Write a complete, SEO-optimized article on the topic: "{request.topic}"

Target word count: {request.target_word_count} words
Primary keyword: {request.topic}

Article Outline:
{outline_text}

SERP Insights:
- Address these themes: {', '.join(serp_analysis['common_themes'][:5])}
- Include these secondary keywords naturally: {', '.join(serp_analysis['keywords'][:5])}
- Answer these questions: {', '.join(serp_analysis['questions'][:3])}

Requirements:
1. Start with an H1 heading (the article title)
2. Write an engaging introduction (150-200 words) that includes the primary keyword naturally
3. Use H2 tags for main sections and H3 tags for subsections
4. Write naturally - avoid keyword stuffing
5. Include specific examples, data, and actionable insights
6. End with a strong conclusion
7. Ensure the total word count is approximately {request.target_word_count} words

Format the article with proper HTML heading tags. Do not include HTML body tags or other HTML structure - just the article content with headings."""

        content = self.llm_client.generate(prompt, system_prompt, temperature=0.8)
        return content.strip()

    def _format_outline(self, outline: Dict) -> str:
        """Format outline dictionary into readable text"""
        if "sections" not in outline:
            return "No outline provided"

        formatted = []
        for section in outline.get("sections", []):
            formatted.append(f"H2: {section.get('h2', 'Untitled')}")
            formatted.append(f"  Description: {section.get('description', '')}")
            for sub in section.get("subsections", []):
                formatted.append(f"  H3: {sub.get('h3', 'Untitled')}")
                formatted.append(f"    Description: {sub.get('description', '')}")

        return "\n".join(formatted)

    def _generate_seo_metadata(
        self, request: ArticleRequest, content: str
    ) -> SEOMetadata:
        """Generate SEO metadata"""
        system_prompt = """You are an SEO expert. Create compelling, keyword-optimized titles and meta descriptions that drive clicks while staying within character limits."""

        prompt = f"""Create SEO metadata for an article about: "{request.topic}"

Article content preview (first 500 chars):
{content[:500]}

Create:
1. Title tag: 50-60 characters, include primary keyword "{request.topic}" near the beginning
2. Meta description: 150-160 characters, compelling and includes primary keyword

Respond in JSON:
{{
  "title": "SEO-optimized title",
  "meta_description": "Compelling meta description"
}}"""

        response = self.llm_client.generate_structured(prompt, system_prompt)
        
        if isinstance(response, dict):
            return SEOMetadata(
                title=response.get("title", request.topic),
                meta_description=response.get("meta_description", ""),
            )
        else:
            # Fallback
            title = f"{request.topic.title()}: Complete Guide 2025"
            return SEOMetadata(
                title=title[:60],
                meta_description=f"Discover everything you need to know about {request.topic}. Expert insights, comparisons, and recommendations.",
            )

    def _analyze_keywords(
        self, request: ArticleRequest, content: str
    ) -> KeywordAnalysis:
        """Analyze keyword usage in content"""
        content_lower = content.lower()
        topic_lower = request.topic.lower()

        # Count primary keyword occurrences
        primary_count = content_lower.count(topic_lower)
        total_words = len(content.split())
        density = (primary_count / total_words * 100) if total_words > 0 else 0

        # Extract secondary keywords (common words that appear multiple times)
        words = content_lower.split()
        word_counts = {}
        for word in words:
            if len(word) > 4 and word not in topic_lower.split():
                word_counts[word] = word_counts.get(word, 0) + 1

        # Get top secondary keywords
        secondary = [
            word
            for word, count in sorted(
                word_counts.items(), key=lambda x: x[1], reverse=True
            )
            if count >= 3
        ][:10]

        return KeywordAnalysis(
            primary_keyword=request.topic,
            secondary_keywords=secondary,
            keyword_density=round(density, 2),
        )

    def _generate_internal_links(
        self, content: str, topic: str
    ) -> List[InternalLink]:
        """Generate internal linking suggestions"""
        system_prompt = """You are an SEO strategist. Identify opportunities for internal linking that would add value to the article."""

        prompt = f"""Analyze this article about "{topic}" and suggest 3-5 internal links that would be valuable to readers.

Article content (first 1000 chars):
{content[:1000]}

For each link, provide:
- Anchor text (the clickable text)
- Suggested target page/topic
- Context (where in the article this link should be placed)

Respond in JSON:
{{
  "links": [
    {{
      "anchor_text": "example anchor text",
      "suggested_target": "related topic or page",
      "context": "where to place this link"
    }}
  ]
}}"""

        response = self.llm_client.generate_structured(prompt, system_prompt)
        
        links = []
        if isinstance(response, dict) and "links" in response:
            for link_data in response["links"][:5]:
                links.append(
                    InternalLink(
                        anchor_text=link_data.get("anchor_text", ""),
                        suggested_target=link_data.get("suggested_target", ""),
                        context=link_data.get("context", ""),
                    )
                )

        # Ensure we have at least 3 links
        while len(links) < 3:
            links.append(
                InternalLink(
                    anchor_text=f"related {topic} resources",
                    suggested_target=f"{topic} resources page",
                    context="In the conclusion section",
                )
            )

        return links[:5]

    def _generate_external_references(
        self, content: str, topic: str, serp_analysis: Dict
    ) -> List[ExternalReference]:
        """Generate external authoritative references"""
        system_prompt = """You are a content researcher. Identify authoritative external sources that would add credibility to the article."""

        prompt = f"""For an article about "{topic}", suggest 2-4 authoritative external references that would add credibility.

These should be:
- Industry reports or studies
- Academic research
- Established publications
- Government or official sources

For each reference, provide:
- Title
- URL (use realistic example URLs)
- Description
- Placement context (where in the article to cite this)

Respond in JSON:
{{
  "references": [
    {{
      "title": "Report Title",
      "url": "https://example.com/report",
      "description": "What this reference covers",
      "placement_context": "Where to cite this"
    }}
  ]
}}"""

        response = self.llm_client.generate_structured(prompt, system_prompt)
        
        refs = []
        if isinstance(response, dict) and "references" in response:
            for ref_data in response["references"][:4]:
                refs.append(
                    ExternalReference(
                        title=ref_data.get("title", ""),
                        url=ref_data.get("url", ""),
                        description=ref_data.get("description", ""),
                        placement_context=ref_data.get("placement_context", ""),
                    )
                )

        # Ensure we have at least 2 references
        while len(refs) < 2:
            refs.append(
                ExternalReference(
                    title=f"{topic.title()} Industry Report 2025",
                    url=f"https://industry-reports.com/{topic.replace(' ', '-')}",
                    description=f"Comprehensive industry analysis on {topic}",
                    placement_context="In the introduction or statistics section",
                )
            )

        return refs[:4]

    def _generate_structured_data(
        self, seo_metadata: SEOMetadata, content: str
    ) -> StructuredData:
        """Generate structured data (JSON-LD)"""
        now = datetime.now().isoformat()
        
        # Extract description from content (first 200 chars)
        description = content[:200].replace("\n", " ").strip()
        if len(description) > 200:
            description = description[:197] + "..."

        return StructuredData(
            headline=seo_metadata.title,
            description=description,
            date_published=now,
            date_modified=now,
        )

    def _extract_headings(self, content: str) -> List[str]:
        """Extract all headings from content"""
        import re

        # Match H2 and H3 tags
        h2_pattern = r"<h2[^>]*>(.*?)</h2>"
        h3_pattern = r"<h3[^>]*>(.*?)</h3>"

        headings = []
        headings.extend(re.findall(h2_pattern, content, re.IGNORECASE | re.DOTALL))
        headings.extend(re.findall(h3_pattern, content, re.IGNORECASE | re.DOTALL))

        # Clean up HTML tags from headings
        cleaned = []
        for heading in headings:
            # Remove any nested HTML tags
            cleaned_heading = re.sub(r"<[^>]+>", "", heading).strip()
            if cleaned_heading:
                cleaned.append(cleaned_heading)

        return cleaned

    def _count_words(self, content: str) -> int:
        """Count words in content"""
        # Remove HTML tags for word count
        import re

        text_only = re.sub(r"<[^>]+>", " ", content)
        words = text_only.split()
        return len(words)

