from agno.models.groq import Groq
from agno.agent import Agent
from dotenv import load_dotenv
from agno.tools.yfinance import YFinanceTools
from agno.tools.reasoning import ReasoningTools

load_dotenv()

agent = Agent(
    model=Groq(id="deepseek-r1-distill-llama-70b"),
    markdown=True,
    instructions=[
        "Use tables to display data.",
        "Include source in your response."
        "Only include the table in your response. No other text."
    ],
    tools=[
        ReasoningTools(add_instructions=True),
        YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True, company_news=True)
    ],
)

agent.print_response("Write a report on AAPL", stream=True, show_full_reasoning=True, stream_intermediate_steps=True)

