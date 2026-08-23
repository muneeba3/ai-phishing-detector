from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.predict import predict_url


app = FastAPI(
    title="Phishing URL Detector API",
    description="Machine learning API for phishing URL detection.",
    version="1.0.0",
)


class URLRequest(BaseModel):
    url: str


@app.get("/")
def root():

    return {
        "name": "Phishing URL Detector API",
        "status": "running",
        "version": "1.0.0",
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/predict")
def predict(request: URLRequest):

    url = request.url.strip()

    if not url:
        raise HTTPException(
            status_code=400,
            detail="URL cannot be empty."
        )

    try:

        result = predict_url(url)

        return {
            "url": result["url"],
            "prediction": result["prediction"],
            "risk_score": result["risk_score"],
            "risk_level": result["risk_level"],
            "phishing_probability": round(
                result["phishing_probability"],
                4
            ),
            "legitimate_probability": round(
                result["legitimate_probability"],
                4
            ),
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )