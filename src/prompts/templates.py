from typing import List
from dataclasses import dataclass

@dataclass
class PromptTemplate:
    """Base class for prompt templates."""
    template: str
    input_variables: List[str]
    
    def format(self, **kwargs) -> str:
        """Format the template with provided variables."""
        return self.template.format(**kwargs)


class SentimentAnalysisPrompts:
    """Prompts for sentiment analysis tasks."""
    
    BASIC_SENTIMENT = PromptTemplate(
       template="""Analyze the sentiment of each customer review in the following list.

    Customer Reviews:
    {feedback_list}

    For each item, return a JSON object with:
    - sentiment: "positive", "negative", or "neutral"
    - confidence: float from 0.0 to 1.0
    - reasoning: a brief justification
    - key_emotions: list of emotions detected

    Return the result as a JSON array, like:
    [
    {{
        "sentiment": "...",
        "confidence": ...,
        "reasoning": "...",
        "key_emotions": ["...", "..."]
    }},
    ...
    ]

    Make sure the JSON is complete and valid.

    Response:
    """,
        input_variables=["feedback_list"]
    )
    
    DISTRIBUTION_SENTIMENT = PromptTemplate(
        template="""Given the following individual sentiment analysis results:

    Sentimental List: {feedback_sentiment_results}

    Calculate the overall sentiment distribution and summarize insights.

    Respond in JSON with:
    - distribution: {{"positive": %, "neutral": %, "negative": %}}
    - dominant_sentiment: most frequent sentiment
    - overall_confidence: average of all confidences

    Response:""",
            input_variables=["feedback_sentiment_results"]
    )

    SENTIMENT_TRENDS = PromptTemplate(
        template="""Analyze the following individual customer sentiment analysis results to identify sentiment trends or patterns.

    Sentiment Data: {feedback_sentiment_results}

    Return a JSON with:
    - trends: list of key emotional or sentiment patterns (e.g., recurring negativity about support, consistent praise for usability)
    - examples: a few short example comments supporting each trend

    Respond in JSON:
    """,
        input_variables=["feedback_sentiment_results"]
    )

    SUMMARY_STATISTICS = PromptTemplate(
    template="""Given the following individual sentiment analysis results:

    Sentiment Results: {feedback_sentiment_results}

    Generate summary statistics in JSON format with:
    - total_comments: total number of feedback entries
    - count_by_sentiment: count of "positive", "neutral", and "negative"
    - average_confidence: average of all confidence scores
    - most_common_emotions: top 3 most frequent emotions mentioned

    Return the result as a JSON array, like:
    [
    {{
        "total_comments": "...",
        "count_by_sentiment": ["...", "...", "..."]
        "average_confidence": "...",
        "most_common_emotions": ["..."]
    }},
    ...
    ]

    Make sure the JSON is complete and valid.
    """,
        input_variables=["feedback_sentiment_results"]
    )



class TopicExtractionPrompts:
    """Prompts for topic extraction and categorization."""
    
    EXTRACT_TOPICS = PromptTemplate(
       template="""Extract key topics and themes from each customer comment in this list:

   Comment: {comment_list}

   Identify:
   - main_topics: primary subjects discussed
   - product_aspects: specific features/aspects mentioned
   - issues: problems or complaints raised
   - praise: positive aspects highlighted

   Format as JSON:""",
       input_variables=["comment_list"]
   )
    

class SummaryPrompts:
    """Prompts for generating summaries and insights."""
    
    FEEDBACK_SUMMARY = PromptTemplate(
       template="""Create a business summary from these customer insights:

    Data Summary: {data_summary}
    Sentiment Analysis: {sentiment_results}
    Topic Analysis: {topic_results}

    Generate only item {request} from the list below:
    1. Executive Summary (2-3 sentences)
    2. Key Findings (3-5 bullet points)
    3. Actionable Recommendations (3-4 specific actions)
    4. Priority Issues (ranked by impact)

    Format as structured business report:""",
        input_variables=["request" ,"data_summary", "sentiment_results", "topic_results"]
    )

