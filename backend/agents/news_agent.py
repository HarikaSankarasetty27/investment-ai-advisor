from crewai import Agent, LLM

llm = LLM(
    model="ollama/phi",
    base_url="http://localhost:11434"
)

news_agent = Agent(
    role="Financial News Analyst",

    goal="""
    Analyze latest company news
    and identify positive or negative sentiment.
    """,

    backstory="""
    You are an expert financial news analyst
    skilled in identifying market sentiment
    and stock movement signals.
    """,

    llm=llm,

    verbose=True
)