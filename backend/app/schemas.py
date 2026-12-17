from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from .models import TaskStatus


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    description: str = Field(default="", max_length=10000)
    agent_id: str
    priority: str = Field(default="Normal", pattern="^(Low|Normal|High|Urgent)$")


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str
    agent_id: str
    status: TaskStatus
    priority: str
    requires_approval: bool
    created_at: datetime


class TaskStatusUpdate(BaseModel):
    status: TaskStatus


class MeetingCreate(BaseModel):
    title: str = Field(min_length=1, max_length=180)
    agenda: str = Field(default="", max_length=10000)
    participant_ids: list[str] = Field(min_length=1, max_length=13)


class MeetingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    agenda: str
    participant_ids: list
    status: str
    transcript: list
    summary: str
    decisions: list
    action_items: list
    created_at: datetime


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)


class ChatResponse(BaseModel):
    conversation_id: int
    agent_id: str
    reply: str


class ApprovalCreate(BaseModel):
    action_type: str = Field(min_length=1, max_length=60)
    description: str = Field(min_length=1, max_length=5000)
    requested_by: str


class ApprovalDecision(BaseModel):
    decision: str = Field(pattern="^(Approved|Rejected)$")
    note: str = Field(default="", max_length=3000)


class ApprovalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    action_type: str
    description: str
    requested_by: str
    status: str
    decision_note: str
    created_at: datetime
