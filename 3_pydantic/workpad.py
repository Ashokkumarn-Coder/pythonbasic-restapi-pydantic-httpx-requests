from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
import uuid

class Role(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT  = "assistant"

class ChatMessage(BaseModel):
   role:Role
   content:str = Field(min_length=1, max_length=1000)
   created_at:datetime = Field(default_factory=datetime.now)

class Conversation(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    messages: list[ChatMessage] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    model: str = Field(default="gpt-4-turbo")
    temperature: float = Field(default=0.5)
    max_tokens: int = Field(default=1000)

    def add_message(self, role: Role, content: str) -> None:
        self.messages.append(ChatMessage(role=role, content=content))

    def get_messages_for_api(self) -> list[dict]:
        return [
            {"role": m.role.value, "content": m.content} for m in self.messages
        ]

conversation = Conversation(model="gpt-4-turbo")

conversation.add_message(Role.SYSTEM, "You are a helpful assistant.")
conversation.add_message(Role.USER, "Hello, how are you?")
conversation.add_message(Role.ASSISTANT, "I'm good, thank you!")
conversation.add_message(Role.USER, "What is the capital of France?")
conversation.add_message(Role.ASSISTANT, "The capital of France is Paris.")


print(conversation.get_messages_for_api())


