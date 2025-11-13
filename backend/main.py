from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import translators as ts

app = FastAPI()

# CORS middleware
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str

class TranslationRequest(BaseModel):
    text: str
    target_language: str

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/chat")
def chat(message: Message):
    # Simple intent recognition
    if "balance" in message.text.lower():
        return {"text": "Your current balance is $1,000.", "intent": "Check Balance"}
    elif "transaction" in message.text.lower():
        return {"text": "Your last transaction was a payment of $50 to Starbucks.", "intent": "Check Transactions"}
    elif "transfer" in message.text.lower():
        return {"text": "To transfer money, please specify the amount and recipient.", "intent": "Transfer Money"}
    else:
        return {"text": f"I'm not sure how to help with that. You said: \"{message.text}\"", "intent": "Unknown"}

@app.post("/translate")
def translate(request: TranslationRequest):
    try:
        translated_text = ts.translate_text(request.text, to_language=request.target_language)
        return {"text": translated_text}
    except Exception as e:
        return {"text": f"Sorry, I couldn't translate that. Error: {e}"}
