import os
from contextlib import asynccontextmanager
# pyrefly: ignore [missing-import]
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timezone
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Setup MongoDB
MONGO_URI = os.getenv("MONGODB_URI")
if not MONGO_URI:
    raise ValueError("MONGODB_URI is not set in environment variables")

client = AsyncIOMotorClient(MONGO_URI)
db = client.codoai_db

# Setup Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash', system_instruction="You are CodoAI, a helpful coding mentor. Help students with their programming questions.")
else:
    model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    client.close()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DemoRequest(BaseModel):
    fullName: str
    email: EmailStr
    phone: str
    organization: str

class ContactMessage(BaseModel):
    fullName: str
    email: EmailStr
    phone: str
    organization: str
    purpose: str
    message: str

class ChatMessage(BaseModel):
    message: str
    history: list[dict] = []

@app.post("/api/demo-request")
async def handle_demo_request(req: DemoRequest):
    data = req.model_dump()
    data["createdAt"] = datetime.now(timezone.utc)
    await db.demo_requests.insert_one(data)
    return {"message": "Demo request received successfully"}

@app.post("/api/contact")
async def handle_contact(req: ContactMessage):
    data = req.model_dump()
    data["createdAt"] = datetime.now(timezone.utc)
    await db.contact_messages.insert_one(data)
    return {"message": "Contact message received successfully"}

@app.post("/api/chat")
async def handle_chat(req: ChatMessage):
    if not model:
        # Mock response if API key is not set
        return {"response": "Thanks for your message! The live CodoAI assistant will be connected here soon (missing GEMINI_API_KEY)."}
    
    try:
        # Format history for Gemini
        formatted_history = []
        for msg in req.history:
            if msg.get("role") in ["user", "model", "assistant"]:
                role = "model" if msg["role"] == "assistant" else msg["role"]
                formatted_history.append({"role": role, "parts": [{"text": msg.get("text", "")}]})
        
        chat = model.start_chat(history=formatted_history)
        response = await chat.send_message_async(req.message)
        
        # Log chat (optional)
        await db.chat_logs.insert_one({
            "message": req.message,
            "response": response.text,
            "createdAt": datetime.now(timezone.utc)
        })
        
        return {"response": response.text}
    except Exception as e:
        print(f"Chat Error: {e}")
        raise HTTPException(status_code=500, detail="Failed to process chat")
