from fastapi import FastAPI, HTTPException, status, Body
from stats import stats
from pydantic import BaseModel

class Item(BaseModel):
    text: str

app = FastAPI()

@app.post("/word-stats")
def text_stats(item: Item):
    if not item.text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,  # constant for 422
            detail="No text is provided"
        )
    return stats(item.text)