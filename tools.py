# ================================
# tools.py
# ================================

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
from langchain_community.document_loaders import PyPDFLoader


# -------------------------------
# Input Schema (IMPORTANT)
# -------------------------------

class FinancialDocumentInput(BaseModel):
    file_path: str = Field(..., description="Path to the financial PDF file")


# -------------------------------
# Financial Document Tool
# -------------------------------

class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads and extracts text from a financial PDF document."

    args_schema: Type[BaseModel] = FinancialDocumentInput

    def _run(self, file_path: str) -> str:
        try:
            loader = PyPDFLoader(file_path)
            documents = loader.load()

            full_text = ""
            for doc in documents:
                full_text += doc.page_content + "\n"

            return full_text

        except Exception as e:
            return f"Error reading PDF: {str(e)}"