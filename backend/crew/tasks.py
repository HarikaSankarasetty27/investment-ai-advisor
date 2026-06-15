from crewai import Task

from agents.news_agent import news_agent
from agents.financial_agent import financial_agent
from agents.analyst_agent import analyst_agent
from agents.advisor_agent import advisor_agent


news_task = Task(
    description="""
    Analyze the latest news about the company
    and identify positive or negative sentiment.
    """,

    expected_output="""
    A summary of company news,
    market sentiment,
    and important risks or opportunities.
    """,

    agent=news_agent
)


financial_task = Task(
    description="""
    Analyze the company's financial metrics
    including valuation and market strength.
    """,

    expected_output="""
    A financial analysis report including
    PE ratio interpretation,
    valuation insights,
    and financial health assessment.
    """,

    agent=financial_agent
)


analysis_task = Task(
    description="""
    Combine news analysis and financial analysis
    to determine overall investment outlook.
    """,

    expected_output="""
    A combined market analysis discussing
    risks, opportunities, and trend direction.
    """,

    agent=analyst_agent
)


advice_task = Task(
    description="""
    Provide final investment recommendation
    for the investor.
    """,

    expected_output="""
    Final investment advice including:
    BUY, HOLD, or SELL recommendation
    with reasoning and risk assessment.
    """,

    agent=advisor_agent
)