from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class LoginData(BaseModel):
    username: str
    password: str

@app.get("/")
def home():
    return {"message": "LoginProject FastAPI Backend Running"}

@app.post("/login")
def login(data: LoginData):
    if data.username == "student" and data.password == "12345":
        return {
            "success": True,
            "message": "Login successful"
        }
    else:
        return {
            "success": False,
            "message": "Invalid username or password"
        }