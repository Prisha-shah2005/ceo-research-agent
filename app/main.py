from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import research_ceo
from app.report_generator import generate_report

app = FastAPI(
    title="CEO Research Agent API",
    description="AI agent that researches founders and CEOs",
    version="1.0"
)

class ResearchResponse(BaseModel):
    report: str


@app.get("/")
def home():
    return {"message": "CEO Research Agent API is running"}


@app.get("/research/{name}", response_model=ResearchResponse)
def research(name: str):

    memory = research_ceo(name)

    report = generate_report(memory)

    return {"report": report}