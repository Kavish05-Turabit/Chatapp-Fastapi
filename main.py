from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from beanie import init_beanie
from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
from models import Message,User

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(database=client.chatapp,document_models=[Message,User])
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_methods=["*"],
    allow_origins = ["*"]
)

@app.get("/")
def Homepage():
    return FileResponse("static/index.html")

@app.post("/")
async def add_message(message: Message):
    await message.insert()
    return "hello"

@app.get("/messages")
async def get_messages():
    messages = await Message.find_all().to_list()
    return messages

@app.post("/login")
async def user_login(user: User):
    await user.insert()
    await user.de
    return "Login Successful! You can message now"

@app.get("/greetuser")
def add_user_glory(gender: bool,name: str = "Nobody"):
    if gender:
        return f"hello Mr {name}"
    else:
        return f"hello Ms {name}"


app.mount("/", StaticFiles(directory="static", html=True), name="static")