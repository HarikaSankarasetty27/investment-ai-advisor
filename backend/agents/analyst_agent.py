from crewai import Agent, LLM

llm = LLM(
    model="ollama/phi",
    base_url="http://localhost:11434"
)

analyst_agent = Agent(
    role="Senior Market Analyst",

    goal="""
    Combine financial data and news sentiment
    to determine investment opportunities and risks.
    """,

    backstory="""
    You are a senior market analyst with expertise
    in stock market behavior, trends,
    and investment strategy.
    """,

    llm=llm,

    verbose=True
)