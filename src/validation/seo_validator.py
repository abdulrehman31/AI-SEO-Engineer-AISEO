"""SEO validation logic"""

import re
from typing import List, Dict
from ..models.output import ArticleOutput, Article


class SEOValidator:
    """Validates articles against SEO best practices"""

    def validate(self, output: ArticleOutput) -> Dict:
        """
        Validate article against SEO criteria.

        Args:
            output: Article output to validate

        Returns:
            Dictionary with validation results:
            - is_valid: Boolean indicating if article passes all checks
            - errors: List of error messages
            - warnings: List of warning messages
            - score: Overall SEO score (0-100)
        """
        errors = []
        warnings = []
        score = 100

        # Check title length
        title_len = len(output.seo_metadata.title)
        if title_len < 30:
            errors.append(f"Title too short ({title_len} chars, minimum 30)")
            score -= 20
        elif title_len > 60:
            warnings.append(f"Title may be too long ({title_len} chars, recommended 50-60)")
            score -= 5

        # Check meta description length
        meta_len = len(output.seo_metadata.meta_description)
        if meta_len < 120:
            errors.append(f"Meta description too short ({meta_len} chars, minimum 120)")
            score -= 15
        elif meta_len > 160:
            warnings.append(f"Meta description may be too long ({meta_len} chars, recommended 150-160)")
            score -= 5

        # Check primary keyword in title
        primary_keyword = output.keyword_analysis.primary_keyword.lower()
        if primary_keyword not in output.seo_metadata.title.lower():
            errors.append("Primary keyword not found in title")
            score -= 20

        # Check primary keyword in introduction
        content_lower = output.article.content.lower()
        # Get first 500 characters as introduction
        introduction = content_lower[:500]
        if primary_keyword not in introduction:
            errors.append("Primary keyword not found in introduction (first 500 chars)")
            score -= 15

        # Check heading hierarchy
        heading_issues = self._check_heading_hierarchy(output.article.content)
        if heading_issues:
            warnings.extend(heading_issues)
            score -= len(heading_issues) * 2

        # Check keyword density
        density = output.keyword_analysis.keyword_density
        if density < 0.5:
            warnings.append(f"Primary keyword density very low ({density}%, recommended 1-2%)")
            score -= 5
        elif density > 3:
            warnings.append(f"Primary keyword density high ({density}%, may be keyword stuffing)")
            score -= 10

        # Check word count
        word_count = output.article.word_count
        # Assuming target was around 1500, check if reasonable
        if word_count < 500:
            errors.append(f"Article too short ({word_count} words, minimum 500)")
            score -= 20
        elif word_count < 1000:
            warnings.append(f"Article may be too short ({word_count} words)")
            score -= 5

        # Check for H1
        if not re.search(r"<h1[^>]*>", output.article.content, re.IGNORECASE):
            errors.append("No H1 heading found")
            score -= 15

        # Check for H2 headings
        h2_count = len(re.findall(r"<h2[^>]*>", output.article.content, re.IGNORECASE))
        if h2_count < 3:
            warnings.append(f"Few H2 headings ({h2_count}, recommended 3-6)")
            score -= 5

        # Check internal links count
        if len(output.internal_links) < 3:
            warnings.append(f"Few internal links ({len(output.internal_links)}, recommended 3-5)")
            score -= 3

        # Check external references count
        if len(output.external_references) < 2:
            warnings.append(f"Few external references ({len(output.external_references)}, recommended 2-4)")
            score -= 3

        score = max(0, score)  # Ensure score doesn't go below 0

        return {
            "is_valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings,
            "score": score,
        }

    def _check_heading_hierarchy(self, content: str) -> List[str]:
        """Check if heading hierarchy is correct"""
        issues = []

        # Find all headings
        h1_matches = list(re.finditer(r"<h1[^>]*>", content, re.IGNORECASE))
        h2_matches = list(re.finditer(r"<h2[^>]*>", content, re.IGNORECASE))
        h3_matches = list(re.finditer(r"<h3[^>]*>", content, re.IGNORECASE))

        # Check for multiple H1s
        if len(h1_matches) > 1:
            issues.append(f"Multiple H1 headings found ({len(h1_matches)}, should be 1)")

        # Check if H3 appears before H2
        if h2_matches and h3_matches:
            first_h2_pos = h2_matches[0].start()
            first_h3_pos = h3_matches[0].start()
            if first_h3_pos < first_h2_pos:
                issues.append("H3 heading appears before first H2 (incorrect hierarchy)")

        return issues

