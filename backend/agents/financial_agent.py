from crewai import Agent, LLM

llm = LLM(
    model="ollama/phi",
    base_url="http://localhost:11434"
)

financial_agent = Agent(
    role="Financial Data Analyst",

    goal="""
    Analyze company financial metrics
    and determine company performance.
    """,

    backstory="""
    You are a professional financial analyst
    experienced in evaluating company valuation,
    PE ratio, market cap, and growth potential.
    """,

    llm=llm,

    verbose=True
)