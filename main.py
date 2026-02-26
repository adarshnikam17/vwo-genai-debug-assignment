from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

app = FastAPI(title="Financial Document Analyzer")


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)

        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"

        # 🔥 MOCK ANALYSIS (No OpenAI call)
        mock_analysis = {
            "summary": "The company demonstrates steady revenue growth with improving profitability.",
            "key_metrics": {
                "Revenue Growth": "12% YoY",
                "Net Profit Margin": "18%",
                "Debt-to-Equity Ratio": "0.65",
                "Current Ratio": "1.9"
            },
            "risk_assessment": "Moderate financial risk due to increasing operational costs and market competition.",
            "investment_insight": "Suitable for long-term investors seeking stable growth with manageable risk."
        }

        return {
            "status": "success",
            "query": query,
            "analysis": mock_analysis,
            "file_processed": file.filename
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {str(e)}"
        )

    finally:
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass