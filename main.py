from fastapi import FastAPI, HTTPException, status
from stats import stats
from pydantic import BaseModel

class WordStatsRequest(BaseModel):
    text: str

app = FastAPI()

@app.post("/word-stats")
def text_stats(req: WordStatsRequest):
    if not req.text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,  # constant for 422
            detail="No text is provided"
        )
    return stats(req.text)