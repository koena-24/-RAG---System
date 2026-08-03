from fastapi import FastAPI, HTTPException
from app.assistant import HandbookAssistant
from app.models import QuestionRequest, AnswerResponse

app = FastAPI(
    title="Student Handbook AI Assistant"
)

assistant = HandbookAssistant()


@app.get("/")
def home():
    return {
        "message": "Student Handbook AI Assistant API"
    }


@app.post("/ask", response_model=AnswerResponse)
def ask(request: QuestionRequest):

    question = request.question.strip()

    if question == "":
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    return assistant.ask(question)