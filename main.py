from dotenv import load_dotenv
load_dotenv()


import logging
import os
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from llm import LLMError, call_llm
from stats import stats


logging.basicConfig(level=logging.INFO)

app = FastAPI()

class WordStatsRequest(BaseModel):
    text: str

class SummarizeRequest(BaseModel):
    text: str = Field(..., max_length=100)

@app.post("/word-stats")
def text_stats(req: WordStatsRequest):
    if not req.text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="No text is provided",
        )
    return stats(req.text)

@app.post("/summarize")
def summarize(req: SummarizeRequest):
    if not req.text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="No text is provided",
        )

    try:
        summary = call_llm(req.text)
    except LLMError:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Something went wrong",
        )

    return {"summary": summary}