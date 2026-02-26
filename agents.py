# ================================
# agents.py
# ================================

# Importing libraries and files
import os
from dotenv import load_dotenv

load_dotenv()

from crewai import Agent, LLM

# -------------------------------
# Load LLM
# -------------------------------

llm = LLM(
    model="gpt-4o-mini",
    temperature=0.2
)

# -------------------------------
# Financial Analyst Agent
# -------------------------------

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents and provide structured investment insights based on data.",
    verbose=True,
    memory=True,
    backstory="You are an experienced financial analyst.",
    tools=[],  # keep empty for now
    llm=llm,
    max_iter=3,
    allow_delegation=True
)

# -------------------------------
# Document Verifier Agent
# -------------------------------

verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify whether the uploaded document is a valid financial document and check its structure.",
    verbose=True,
    memory=True,
    backstory=(
        "You validate financial documents before analysis "
        "and ensure the content is relevant."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# -------------------------------
# Investment Advisor Agent
# -------------------------------

investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide responsible and practical investment recommendations based on analysis.",
    verbose=True,
    backstory=(
        "You are a certified investment advisor with experience "
        "in equity markets and portfolio management."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)

# -------------------------------
# Risk Assessment Agent
# -------------------------------

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Assess financial risk factors and identify potential red flags.",
    verbose=True,
    backstory=(
        "You specialize in financial risk evaluation including "
        "liquidity risk, credit risk, and market volatility."
    ),
    llm=llm,
    max_iter=2,
    allow_delegation=False
)