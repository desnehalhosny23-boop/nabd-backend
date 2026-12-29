import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

class GenerateRequest(BaseModel):
    prompt: str = ""
    message: str = ""

@app.get("/")
def root():
    return {"status": "Nabd API is running"}

@app.post("/api/generate")
def generate(req: GenerateRequest):
    user_text = (req.prompt or req.message).strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="Empty prompt")

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "أنت نبض، مساعد ذكي ولطيف."},
                {"role": "user", "content": user_text},
            ],
        )
        reply = response.choices[0].message.content
        return {"response": reply, "reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))