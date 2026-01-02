from beanie import Document
from datetime import datetime
from pydantic import Field

class Message(Document):
    userid: str
    content: str
    time: datetime = Field(default_factory=datetime.now)
    
    class Settings:
        name = "messages"


class User(Document):
    username: str
    password: str
    
    class Settings:
        name = "users"