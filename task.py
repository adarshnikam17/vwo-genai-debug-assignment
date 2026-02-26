# ================================
# task.py
# ================================

from crewai import Task
from agents import financial_analyst
from tools import FinancialDocumentTool


# --------------------------------
# Main Financial Analysis Task
# --------------------------------

analyze_financial_document = Task(
    description=(
        "Read the financial document from {file_path} and "
        "analyze it to answer the user's query: {query}. "
        "Extract key financial metrics, evaluate profitability, "
        "liquidity, debt position, risks, and provide investment insights."
    ),
    expected_output=(
        "A structured financial analysis report including:\n"
        "- Financial Summary\n"
        "- Key Ratios\n"
        "- Risk Assessment\n"
        "- Investment Recommendation\n"
        "- Clear professional explanation"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool()],
    async_execution=False,
)