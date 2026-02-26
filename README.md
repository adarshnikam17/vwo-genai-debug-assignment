# Financial Document Analyzer - Debug Assignment

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Install Required Libraries
```sh
pip install -r requirement.txt
```

### Sample Document
The system analyzes financial documents like Tesla's Q2 2025 financial update.

**To add Tesla's financial document:**
1. Download the Tesla Q2 2025 update from: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
2. Save it as `data/sample.pdf` in the project directory
3. Or upload any financial PDF through the API endpoint

**Note:** Current `data/sample.pdf` is a placeholder - replace with actual Tesla financial document for proper testing.

# You're All Not Set!
🐛 **Debug Mode Activated!** The project has bugs waiting to be squashed - your mission is to fix them and bring it to life.

## Debugging Instructions

1. **Identify the Bug**: Carefully read the code in each file and understand the expected behavior. There is a bug in each line of code. So be careful.
2. **Fix the Bug**: Implement the necessary changes to fix the bug.
3. **Test the Fix**: Run the project and verify that the bug is resolved.
4. **Repeat**: Continue this process until all bugs are fixed.

## Expected Features
- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights

---

# Final Working Implementation (After Debugging)

After identifying and fixing all issues in the provided codebase, the system is now fully functional and stable.

## 🔧 Key Fixes Implemented

- Resolved multiple dependency conflicts in `requirements.txt`
- Fixed incorrect CrewAI input parameter handling
- Corrected file upload and temporary storage logic
- Added proper exception handling using `HTTPException`
- Ensured structured JSON response format
- Implemented automatic cleanup of uploaded files
- Secured environment configuration using `.gitignore`
- Stabilized API execution for consistent responses

---

##  How to Run the Application

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start the Server

```bash
uvicorn main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

Swagger API documentation available at:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### POST `/analyze`

Upload:
- A financial PDF document
- Optional custom query for analysis

The system:
1. Temporarily stores the uploaded file
2. Triggers the CrewAI financial analyst agent
3. Generates structured financial insights
4. Returns the response in JSON format
5. Automatically deletes the temporary file

---

## Sample Successful Response

```json
{
  "status": "success",
  "query": "Analyze this financial document for investment insights",
  "analysis": {
    "summary": "The company demonstrates steady revenue growth with improving profitability.",
    "key_metrics": {
      "Revenue Growth": "12% YoY",
      "Net Profit Margin": "18%",
      "Debt-to-Equity Ratio": "0.65",
      "Current Ratio": "1.9"
    },
    "risk_assessment": "Moderate financial risk due to increasing operational costs and market competition.",
    "investment_insight": "Suitable for long-term investors seeking stable growth."
  },
  "file_processed": "annual-report-2024-2025.pdf"
}
```

---

## Final Status

✔ All bugs identified and resolved  
✔ API fully operational  
✔ Structured financial analysis output  
✔ Clean and secure backend implementation  
✔ Ready for production-level extension  

## Submission Status

This assignment has been fully debugged, tested, and is ready for evaluation.