from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class KYCRequest(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: str
    id_number: str


@app.post("/kyc/check")
def kyc_check(request: KYCRequest):
    # Simulate random result
    risk_score = random.randint(1, 100)

    if risk_score < 30:
        result = "clear"
        risk_level = "low"
    elif risk_score < 70:
        result = "review"
        risk_level = "medium"
    else:
        result = "reject"
        risk_level = "high"

    return {
        "transaction_id": f"kyc_{random.randint(100000,999999)}",
        "status": "completed",
        "result": result,
        "identity_verification": {
            "match": True,
            "confidence_score": round(random.uniform(0.8, 0.99), 2)
        },
        "watchlist_check": {
            "sanctions_match": risk_level == "high",
            "pep_match": risk_level == "high"
        },
        "risk_assessment": {
            "risk_level": risk_level,
            "risk_score": risk_score
        }
    }
