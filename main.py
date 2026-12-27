from fastapi import FastAPI, HTTPException, status
from stats import stats

app = FastAPI()

@app.post("/word-stats")
def text_stats(str:str):
    if not str.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,  # constant for 422
            detail="No text is provided"
        )
    return stats(str)