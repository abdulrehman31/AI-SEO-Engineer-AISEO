"""SERP analysis logic"""

from typing import List, Dict, Set
from collections import Counter
import re

from .mock_data import SERPResult, MockSERPProvider


class SERPAnalyzer:
    """Analyzes SERP results to extract insights for content generation"""

    def __init__(self, use_mock: bool = True):
        """
        Initialize SERP analyzer.

        Args:
            use_mock: If True, use mock data. If False, integrate with real SERP API.
        """
        self.use_mock = use_mock
        self.mock_provider = MockSERPProvider()

    def fetch_serp_results(self, topic: str) -> List[SERPResult]:
        """
        Fetch SERP results for a given topic.

        Args:
            topic: Search topic/keyword

        Returns:
            List of SERP results
        """
        if self.use_mock:
            return self.mock_provider.generate_mock_results(topic)
        else:
            # In production, this would call a real SERP API
            # Example: SerpAPI, DataForSEO, ValueSERP
            raise NotImplementedError("Real SERP API integration not implemented")

    def analyze_serp(self, topic: str) -> Dict:
        """
        Analyze SERP results and extract insights.

        Args:
            topic: Search topic/keyword

        Returns:
            Dictionary containing analysis results:
            - common_themes: List of common themes/topics
            - content_types: Types of content ranking (guides, lists, reviews, etc.)
            - keywords: Common keywords found in titles
            - questions: Common questions from snippets
            - serp_results: Original SERP results
        """
        results = self.fetch_serp_results(topic)

        # Extract common themes from titles and snippets
        all_text = " ".join([r.title + " " + r.snippet for r in results])
        themes = self._extract_themes(all_text, topic)

        # Identify content types
        content_types = self._identify_content_types(results)

        # Extract keywords
        keywords = self._extract_keywords(results, topic)

        # Extract questions
        questions = self._extract_questions(results)

        return {
            "common_themes": themes,
            "content_types": content_types,
            "keywords": keywords,
            "questions": questions,
            "serp_results": results,
        }

    def _extract_themes(self, text: str, primary_topic: str) -> List[str]:
        """Extract common themes from SERP text"""
        # Remove common stop words and the primary topic
        stop_words = {
            "the",
            "a",
            "an",
            "and",
            "or",
            "but",
            "in",
            "on",
            "at",
            "to",
            "for",
            "of",
            "with",
            "by",
            "is",
            "are",
            "was",
            "were",
            "be",
            "been",
            "being",
            "have",
            "has",
            "had",
            "do",
            "does",
            "did",
            "will",
            "would",
            "should",
            "could",
            "may",
            "might",
            "must",
            "can",
            "this",
            "that",
            "these",
            "those",
        }

        # Extract meaningful words (3+ characters, not stop words)
        words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
        topic_words = set(primary_topic.lower().split())

        # Filter out stop words and topic words
        filtered_words = [
            w
            for w in words
            if w not in stop_words and w not in topic_words and len(w) > 3
        ]

        # Count frequency
        word_counts = Counter(filtered_words)

        # Return top themes
        themes = [word for word, count in word_counts.most_common(10)]
        return themes[:8]  # Return top 8 themes

    def _identify_content_types(self, results: List[SERPResult]) -> List[str]:
        """Identify types of content ranking"""
        content_types = set()

        for result in results:
            title_lower = result.title.lower()
            snippet_lower = result.snippet.lower()

            if any(word in title_lower for word in ["guide", "how to", "tutorial"]):
                content_types.add("guide")
            if any(word in title_lower for word in ["best", "top", "review", "comparison"]):
                content_types.add("list/review")
            if any(word in title_lower for word in ["vs", "comparison", "alternatives"]):
                content_types.add("comparison")
            if any(word in snippet_lower for word in ["free", "affordable", "budget"]):
                content_types.add("budget-focused")
            if any(word in title_lower for word in ["faq", "questions", "answers"]):
                content_types.add("faq")

        return list(content_types) if content_types else ["general"]

    def _extract_keywords(self, results: List[SERPResult], primary_topic: str) -> List[str]:
        """Extract secondary keywords from SERP results"""
        all_text = " ".join([r.title + " " + r.snippet for r in results])
        words = re.findall(r"\b[a-zA-Z]{4,}\b", all_text.lower())

        # Count frequency, excluding common words
        word_counts = Counter(words)
        common_words = {
            "that",
            "this",
            "with",
            "from",
            "they",
            "have",
            "been",
            "what",
            "your",
            "will",
            "their",
            "there",
            "these",
            "about",
            "which",
            "would",
        }

        keywords = [
            word
            for word, count in word_counts.most_common(20)
            if word not in common_words
            and word not in primary_topic.lower().split()
            and count >= 2
        ]

        return keywords[:10]  # Return top 10 secondary keywords

    def _extract_questions(self, results: List[SERPResult]) -> List[str]:
        """Extract questions from SERP snippets"""
        questions = []
        question_pattern = re.compile(r"[^.!?]*\?")

        for result in results:
            matches = question_pattern.findall(result.snippet)
            questions.extend([q.strip() for q in matches if len(q.strip()) > 10])

        return questions[:5]  # Return top 5 questions

