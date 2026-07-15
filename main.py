from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)


class CaptionRequest(BaseModel):
    platform: str
    topic: str
    tone: str


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.post("/generate")
def generate_caption(data: CaptionRequest):

    prompt = f"""
Generate a social media caption.

Platform: {data.platform}
Topic: {data.topic}
Tone: {data.tone}

Include emojis and 5 relevant hashtags.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "caption": response.text
    }