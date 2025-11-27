"""Content quality scoring"""

import re
from typing import Dict
from ..models.output import ArticleOutput


class QualityScorer:
    """Scores content quality"""

    def score(self, output: ArticleOutput) -> Dict:
        """
        Score article quality.

        Args:
            output: Article output to score

        Returns:
            Dictionary with quality metrics:
            - overall_score: Overall quality score (0-100)
            - readability_score: Readability score
            - engagement_score: Engagement potential score
            - seo_score: SEO optimization score
            - structure_score: Structure and organization score
            - recommendations: List of improvement recommendations
        """
        readability_score = self._score_readability(output)
        engagement_score = self._score_engagement(output)
        seo_score = self._score_seo_optimization(output)
        structure_score = self._score_structure(output)

        overall_score = (
            readability_score * 0.3
            + engagement_score * 0.25
            + seo_score * 0.25
            + structure_score * 0.2
        )

        recommendations = self._generate_recommendations(
            output, readability_score, engagement_score, seo_score, structure_score
        )

        return {
            "overall_score": round(overall_score, 2),
            "readability_score": round(readability_score, 2),
            "engagement_score": round(engagement_score, 2),
            "seo_score": round(seo_score, 2),
            "structure_score": round(structure_score, 2),
            "recommendations": recommendations,
        }

    def _score_readability(self, output: ArticleOutput) -> float:
        """Score readability"""
        content = output.article.content
        text_only = re.sub(r"<[^>]+>", " ", content)

        # Calculate average sentence length
        sentences = re.split(r"[.!?]+", text_only)
        sentences = [s.strip() for s in sentences if s.strip()]
        if not sentences:
            return 50.0

        avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences)

        # Calculate average word length
        words = text_only.split()
        if not words:
            return 50.0

        avg_word_length = sum(len(w) for w in words) / len(words)

        # Score based on readability metrics
        score = 100.0

        # Penalize very long sentences (hard to read)
        if avg_sentence_length > 25:
            score -= 20
        elif avg_sentence_length > 20:
            score -= 10

        # Penalize very long words (complex vocabulary)
        if avg_word_length > 6:
            score -= 15
        elif avg_word_length > 5:
            score -= 5

        # Check for paragraph breaks
        paragraphs = content.split("</p>")
        if len(paragraphs) < 5:
            score -= 10

        return max(0, min(100, score))

    def _score_engagement(self, output: ArticleOutput) -> float:
        """Score engagement potential"""
        content = output.article.content.lower()
        score = 70.0  # Base score

        # Check for engaging elements
        engaging_words = [
            "discover",
            "learn",
            "explore",
            "uncover",
            "reveal",
            "essential",
            "proven",
            "effective",
            "powerful",
            "ultimate",
        ]

        engaging_count = sum(1 for word in engaging_words if word in content)
        score += min(engaging_count * 3, 15)

        # Check for questions (engages readers)
        question_count = len(re.findall(r"\?", content))
        score += min(question_count * 2, 10)

        # Check for lists (scannable content)
        list_count = len(re.findall(r"<li[^>]*>", content, re.IGNORECASE))
        score += min(list_count * 0.5, 5)

        return max(0, min(100, score))

    def _score_seo_optimization(self, output: ArticleOutput) -> float:
        """Score SEO optimization"""
        score = 80.0  # Base score

        # Check keyword density
        density = output.keyword_analysis.keyword_density
        if 1.0 <= density <= 2.0:
            score += 10  # Optimal range
        elif 0.5 <= density < 1.0 or 2.0 < density <= 2.5:
            score += 5
        elif density > 2.5:
            score -= 10  # Potential keyword stuffing

        # Check secondary keywords
        if len(output.keyword_analysis.secondary_keywords) >= 5:
            score += 10

        # Check internal links
        if len(output.internal_links) >= 3:
            score += 5

        # Check external references
        if len(output.external_references) >= 2:
            score += 5

        return max(0, min(100, score))

    def _score_structure(self, output: ArticleOutput) -> float:
        """Score article structure"""
        content = output.article.content
        score = 70.0  # Base score

        # Check for H1
        if re.search(r"<h1[^>]*>", content, re.IGNORECASE):
            score += 10

        # Check for H2 headings
        h2_count = len(re.findall(r"<h2[^>]*>", content, re.IGNORECASE))
        if h2_count >= 4:
            score += 10
        elif h2_count >= 3:
            score += 5

        # Check for H3 headings
        h3_count = len(re.findall(r"<h3[^>]*>", content, re.IGNORECASE))
        if h3_count >= 6:
            score += 10

        # Check word count (assuming target around 1500)
        word_count = output.article.word_count
        if 1200 <= word_count <= 1800:
            score += 10
        elif 1000 <= word_count < 1200 or 1800 < word_count <= 2000:
            score += 5

        return max(0, min(100, score))

    def _generate_recommendations(
        self,
        output: ArticleOutput,
        readability: float,
        engagement: float,
        seo: float,
        structure: float,
    ) -> List[str]:
        """Generate improvement recommendations"""
        recommendations = []

        if readability < 70:
            recommendations.append(
                "Improve readability: Use shorter sentences and simpler vocabulary"
            )

        if engagement < 70:
            recommendations.append(
                "Increase engagement: Add more questions, examples, and actionable insights"
            )

        if seo < 70:
            recommendations.append(
                "Enhance SEO: Optimize keyword density and add more internal/external links"
            )

        if structure < 70:
            recommendations.append(
                "Improve structure: Add more headings and better organize content sections"
            )

        if output.keyword_analysis.keyword_density < 0.5:
            recommendations.append(
                "Increase primary keyword usage naturally throughout the article"
            )

        if len(output.internal_links) < 3:
            recommendations.append("Add more internal links to related content")

        if len(output.external_references) < 2:
            recommendations.append(
                "Add more authoritative external references to increase credibility"
            )

        return recommendations

