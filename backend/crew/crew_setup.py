from crewai import Crew

from agents.news_agent import news_agent
from agents.financial_agent import financial_agent
from agents.analyst_agent import analyst_agent
from agents.advisor_agent import advisor_agent

from crew.tasks import (
    news_task,
    financial_task,
    analysis_task,
    advice_task
)

investment_crew = Crew(
    agents=[
        news_agent,
        financial_agent,
        analyst_agent,
        advisor_agent
    ],

    tasks=[
        news_task,
        financial_task,
        analysis_task,
        advice_task
    ],

    verbose=True
)