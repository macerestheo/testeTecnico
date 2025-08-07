import os 
from dotenv import load_dotenv
import openai

from src.prompts.templates import SentimentAnalysisPrompts, TopicExtractionPrompts, SummaryPrompts
from src.agents.tools import SentimentAggregationTool, TopicExtractionTool
from src.agents.workflow import WorkflowNodes
from src.agents.state import AgentState, update_state_with_error
from src.llm.providers import OpenAIProvider

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def run_openai_completion(prompt: str):
    client = openai.OpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),  # ou OPENROUTER_API_KEY, GROQ_API_KEY
        base_url=os.getenv("OPENROUTER_BASE_URL")  # opcional se estiver usando OpenAI diretamente
    )
    response = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL"),  # Modelo vindo do .env
        messages=[{"role": "user", "content": prompt}],
        temperature=float(os.getenv("TEMPERATURE", 0.7)),
        max_tokens=int(os.getenv("MAX_TOKENS", 500)),
    )
    return response.choices[0].message.content

def test_sentiment():
    sample_feedback = "I love the new design! It works flawlessly."
    prompt = SentimentAnalysisPrompts.BASIC_SENTIMENT.format(feedback=sample_feedback)
    print("=== Sentiment Analysis Prompt ===")
    print(prompt)
    print("=== OpenAI Response ===")
    print(run_openai_completion(prompt))

def test_topic_extraction():
    sample_comment = "The battery life is great, but the screen resolution could be better."
    prompt = TopicExtractionPrompts.EXTRACT_TOPICS.format(comment=sample_comment)
    print("=== Topic Extraction Prompt ===")
    print(prompt)
    print("=== OpenAI Response ===")
    print(run_openai_completion(prompt))

def test_summary():
    sample_summary = "There are 100 reviews with an average rating of 4.2 stars."
    sample_sentiment_results = '{"sentiment": "positive", "confidence": 0.95}'
    sample_topic_results = '{"main_topics": ["battery", "screen"], "issues": ["resolution"]}'
    
    prompt = SummaryPrompts.FEEDBACK_SUMMARY.format(
        data_summary=sample_summary,
        sentiment_results=sample_sentiment_results,
        topic_results=sample_topic_results
    )
    print("=== Summary Generation Prompt ===")
    print(prompt)
    print("=== OpenAI Response ===")
    print(run_openai_completion(prompt))

if __name__ == "__main__":
    from src.data.processor import DataProcessor
    
    # data processor
    processor = DataProcessor(data_path="data")
    df = processor.load_customer_comments("customer_comment.csv")
    df = processor._clean_comments_data(df)

    # create the state data_summary
    data_summary = processor.get_data_summary(df)

    comments = df["comment"].dropna().tolist()

    # create the state topic_extraction
    tool_extraction = TopicExtractionTool(llm_provider=OpenAIProvider(api_key=os.getenv("OPENROUTER_API_KEY")))
    tool_extraction.set_data(comments[:5])  # problem with the token limit 
    topic_extraction = tool_extraction._run()

    # create the state sentiment_analysis
    tool_sentiment = SentimentAggregationTool()
    tool_sentiment.set_sentiment_data(comments[:5])  # problem with the token limit 
    sentiment_analysis = tool_sentiment._run(aggregation_type="summary")  
    print(sentiment_analysis)

    # state: AgentState = {
    #     "analysis_results": {
    #         "data_summary": data_summary,
    #         "topic_extraction": topic_extraction,
    #         "sentiment_analysis": sentiment_analysis["summary_statistics"]
    #     }
    # }
  
    # workFlow = WorkflowNodes (
    #     data_processor=DataProcessor,
    #     llm_providers={"openai": OpenAIProvider(api_key=os.getenv("OPENROUTER_API_KEY"))},
    #     llm_to_use="openai"
    # )
    # final_state = workFlow.generate_final_summary(state)

    # print(final_state["analysis_results"]["final_summary"])




    