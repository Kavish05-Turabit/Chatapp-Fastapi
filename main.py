from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from beanie import init_beanie
from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
from models import Message,User
from rabbitmq_setup import rabbitMQcon,rabbitMQprod
import threading

def run_consumer():
    while True:
        try:
            consumer = rabbitMQcon(queue="chatapp")
            consumer.consume()
        except Exception as e:
            print(e)

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(database=client.chatapp,document_models=[Message,User])

    consumer_thread = threading.Thread(target=run_consumer,daemon=True)
    consumer_thread.start()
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
    try:
        producer = rabbitMQprod(queue="chatapp")
        producer.publish(message.content)
    except Exception as e:
        print("Error while entering in producer",e)
    return {"status": "Message queued"}

@app.get("/messages")
async def get_messages():
    messages = await Message.find_all().to_list()
    return messages[::-1]

@app.post("/login")
async def user_login(user: User):
    await user.insert()
    return "Login Successful! You can message now"

@app.get("/greetuser")
def add_user_glory(gender: bool,name: str = "Nobody"):
    if gender:
        return f"hello Mr {name}"
    else:
        return f"hello Ms {name}"


app.mount("/", StaticFiles(directory="static", html=True), name="static")