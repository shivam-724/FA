from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Configure the API key
genai.configure(api_key=os.getenv("API_KEY"))

class EmailCheck(BaseModel):
    sender: str
    receiver: str
    email: str

@app.get("/")
def root():
    return {"message": "Welcome to my API"}

@app.post("/api/check")
async def check_email(data: EmailCheck):
    try:
        sender = data.sender
        receiver = data.receiver
        content = data.email

        model = genai.GenerativeModel("gemini-2.5-flash")


        prompt = (
            f"{sender} and {receiver} contain the sender and receiver emails. "
            f"{content} contains the email text. Perform basic phishing detection "
            f"and return JSON with a risk score out of 100."
        )

        result = model.generate_content(prompt)

        return {"result": result.text}

    except Exception as e:
        return {"error": str(e)}
