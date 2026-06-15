from crewai import Agent, LLM

llm = LLM(
    model="ollama/phi",
    base_url="http://localhost:11434"
)

advisor_agent = Agent(
    role="Investment Advisor",

    goal="""
    Provide final investment recommendations
    with proper reasoning and risk analysis.
    """,

    backstory="""
    You are a trusted investment advisor helping
    investors make informed decisions
    based on AI-driven analysis.
    """,

    llm=llm,

    verbose=True
)