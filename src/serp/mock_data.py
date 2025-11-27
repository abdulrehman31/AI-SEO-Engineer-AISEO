"""Mock SERP data provider for development and testing"""

from typing import List
from pydantic import BaseModel


class SERPResult(BaseModel):
    """Single search result"""

    rank: int
    url: str
    title: str
    snippet: str


class MockSERPProvider:
    """Provides realistic mock SERP data"""

    @staticmethod
    def generate_mock_results(topic: str) -> List[SERPResult]:
        """
        Generate realistic mock SERP results for a given topic.
        In production, this would be replaced with actual API calls.
        """
        # Normalize topic for consistent mock data
        topic_lower = topic.lower()

        # Generate contextually relevant mock results
        mock_results = []

        # Result 1 - Comprehensive list article
        mock_results.append(
            SERPResult(
                rank=1,
                url=f"https://example.com/{topic_lower.replace(' ', '-')}",
                title=f"15 Best {topic.title()} in 2025: Complete Guide",
                snippet=f"Discover the top {topic} that professionals recommend. Our comprehensive guide covers features, pricing, and real user reviews to help you make the best choice.",
            )
        )

        # Result 2 - Comparison article
        mock_results.append(
            SERPResult(
                rank=2,
                url=f"https://techblog.com/{topic_lower.replace(' ', '-')}-comparison",
                title=f"{topic.title()}: Top 10 Options Compared (2025 Review)",
                snippet=f"Compare the leading {topic} side-by-side. We've tested each option and provide detailed analysis of pros, cons, pricing, and best use cases.",
            )
        )

        # Result 3 - Beginner's guide
        mock_results.append(
            SERPResult(
                rank=3,
                url=f"https://guide.com/beginner-{topic_lower.replace(' ', '-')}",
                title=f"Beginner's Guide to {topic.title()}: Everything You Need to Know",
                snippet=f"New to {topic}? This complete guide explains what they are, why they matter, and how to get started. Perfect for beginners looking to understand the basics.",
            )
        )

        # Result 4 - Expert review
        mock_results.append(
            SERPResult(
                rank=4,
                url=f"https://expertreviews.com/{topic_lower.replace(' ', '-')}-review",
                title=f"Expert Review: The Best {topic.title()} for Professionals",
                snippet=f"Our team of experts spent months testing {topic}. Here's our honest review of what works, what doesn't, and what you should consider before buying.",
            )
        )

        # Result 5 - Free/affordable options
        mock_results.append(
            SERPResult(
                rank=5,
                url=f"https://budget.com/free-{topic_lower.replace(' ', '-')}",
                title=f"10 Free and Affordable {topic.title()} (2025)",
                snippet=f"Looking for budget-friendly {topic}? We've rounded up the best free and low-cost options that don't compromise on quality or features.",
            )
        )

        # Result 6 - Industry report
        mock_results.append(
            SERPResult(
                rank=6,
                url=f"https://industry.com/{topic_lower.replace(' ', '-')}-trends",
                title=f"{topic.title()} Trends and Statistics: 2025 Industry Report",
                snippet=f"Latest industry data on {topic} adoption, market trends, and future predictions. Based on surveys of 10,000+ professionals.",
            )
        )

        # Result 7 - How-to guide
        mock_results.append(
            SERPResult(
                rank=7,
                url=f"https://howto.com/{topic_lower.replace(' ', '-')}-guide",
                title=f"How to Choose the Right {topic.title()}: Step-by-Step Guide",
                snippet=f"Choosing the right {topic} can be overwhelming. Follow our step-by-step process to evaluate your needs, compare options, and make an informed decision.",
            )
        )

        # Result 8 - Case study
        mock_results.append(
            SERPResult(
                rank=8,
                url=f"https://casestudy.com/{topic_lower.replace(' ', '-')}-success",
                title=f"Case Study: How We Improved Efficiency with {topic.title()}",
                snippet=f"Real-world case study showing how implementing {topic} increased productivity by 40%. Learn from our experience and avoid common pitfalls.",
            )
        )

        # Result 9 - FAQ/Common questions
        mock_results.append(
            SERPResult(
                rank=9,
                url=f"https://faq.com/{topic_lower.replace(' ', '-')}-questions",
                title=f"Frequently Asked Questions About {topic.title()}",
                snippet=f"Get answers to the most common questions about {topic}. From pricing to features to implementation, we cover everything you need to know.",
            )
        )

        # Result 10 - Alternative/comparison
        mock_results.append(
            SERPResult(
                rank=10,
                url=f"https://alternatives.com/{topic_lower.replace(' ', '-')}-alternatives",
                title=f"10 Best {topic.title()} Alternatives You Should Consider",
                snippet=f"Exploring alternatives to popular {topic}? Here are 10 excellent options that might better fit your specific needs and budget.",
            )
        )

        return mock_results

