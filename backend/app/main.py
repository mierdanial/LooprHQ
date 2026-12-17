from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .config import get_settings
from .db import Base, engine, get_db
from . import models
from .agents import AGENTS, get_agent, requires_human_approval
from .schemas import (TaskCreate, TaskRead, TaskStatusUpdate, MeetingCreate, MeetingRead,
                      ChatRequest, ChatResponse, ApprovalCreate, ApprovalDecision, ApprovalRead)
from .security import require_api_access
from .services.llm import generate_reply


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    if settings.app_env == "production" and not settings.loopr_api_token:
        raise RuntimeError("LOOPR_API_TOKEN must be configured in production.")
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="LOOPR AI HQ API", version="0.2.0",
              description="Private, approval-first agency coordination API.", lifespan=lifespan)
settings = get_settings()
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins,
                   allow_credentials=False, allow_methods=["GET", "POST", "PATCH"],
                   allow_headers=["Authorization", "Content-Type"])


@app.get("/health")
def health():
    return {"status": "ok", "service": "loopr-hq-api", "mode": settings.app_env}


@app.get("/api/agents", dependencies=[Depends(require_api_access)])
def list_agents():
    return [{"id": a.id, "name": a.name, "role": a.role, "department": a.department,
             "personality": a.personality, "responsibilities": a.responsibilities} for a in AGENTS]


@app.get("/api/tasks", response_model=list[TaskRead], dependencies=[Depends(require_api_access)])
def list_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).order_by(models.Task.created_at.desc()).all()


@app.post("/api/tasks", response_model=TaskRead, status_code=201, dependencies=[Depends(require_api_access)])
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    if not get_agent(payload.agent_id):
        raise HTTPException(status_code=404, detail="Unknown agent")
    task = models.Task(**payload.model_dump(), status=models.TaskStatus.pending)
    db.add(task)
    db.flush()
    db.add(models.AuditEvent(actor="human", event_type="task.created", entity_type="task",
                             entity_id=str(task.id), details={"title": task.title, "agent_id": task.agent_id}))
    db.commit()
    db.refresh(task)
    return task


@app.patch("/api/tasks/{task_id}", response_model=TaskRead, dependencies=[Depends(require_api_access)])
def update_task(task_id: int, payload: TaskStatusUpdate, db: Session = Depends(get_db)):
    task = db.get(models.Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    old = task.status.value
    task.status = payload.status
    db.add(models.AuditEvent(actor="human", event_type="task.status_changed", entity_type="task",
                             entity_id=str(task.id), details={"from": old, "to": payload.status.value}))
    db.commit()
    db.refresh(task)
    return task


@app.post("/api/meetings", response_model=MeetingRead, status_code=201, dependencies=[Depends(require_api_access)])
def create_meeting(payload: MeetingCreate, db: Session = Depends(get_db)):
    unknown = sorted(set(payload.participant_ids) - {a.id for a in AGENTS})
    if unknown:
        raise HTTPException(status_code=422, detail=f"Unknown participants: {', '.join(unknown)}")
    meeting = models.Meeting(**payload.model_dump())
    db.add(meeting)
    db.flush()
    db.add(models.AuditEvent(actor="human", event_type="meeting.created", entity_type="meeting",
                             entity_id=str(meeting.id), details={"participants": meeting.participant_ids}))
    db.commit()
    db.refresh(meeting)
    return meeting


@app.get("/api/meetings", response_model=list[MeetingRead], dependencies=[Depends(require_api_access)])
def list_meetings(db: Session = Depends(get_db)):
    return db.query(models.Meeting).order_by(models.Meeting.created_at.desc()).all()


@app.post("/api/agents/{agent_id}/chat", response_model=ChatResponse, dependencies=[Depends(require_api_access)])
async def chat(agent_id: str, payload: ChatRequest, conversation_id: int | None = None,
               db: Session = Depends(get_db)):
    agent = get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Unknown agent")
    conversation = db.get(models.Conversation, conversation_id) if conversation_id else None
    if conversation and conversation.agent_id != agent_id:
        raise HTTPException(status_code=400, detail="Conversation belongs to another agent")
    if conversation is None:
        conversation = models.Conversation(agent_id=agent_id, messages=[])
        db.add(conversation)
        db.flush()
    history = list(conversation.messages or [])
    reply = await generate_reply(agent, history, payload.message)
    conversation.messages = history + [{"role": "user", "content": payload.message},
                                        {"role": "assistant", "content": reply}]
    db.add(models.AuditEvent(actor="human", event_type="agent.message", entity_type="conversation",
                             entity_id=str(conversation.id), details={"agent_id": agent_id}))
    db.commit()
    return ChatResponse(conversation_id=conversation.id, agent_id=agent_id, reply=reply)


@app.post("/api/approvals", response_model=ApprovalRead, status_code=201, dependencies=[Depends(require_api_access)])
def request_approval(payload: ApprovalCreate, db: Session = Depends(get_db)):
    if not requires_human_approval(payload.action_type):
        raise HTTPException(status_code=400, detail="This action type is not in the protected-action registry.")
    approval = models.Approval(**payload.model_dump())
    db.add(approval)
    db.flush()
    db.add(models.AuditEvent(actor=payload.requested_by, event_type="approval.requested",
                             entity_type="approval", entity_id=str(approval.id),
                             details={"action_type": approval.action_type}))
    db.commit()
    db.refresh(approval)
    return approval


@app.get("/api/approvals", response_model=list[ApprovalRead], dependencies=[Depends(require_api_access)])
def list_approvals(db: Session = Depends(get_db)):
    return db.query(models.Approval).order_by(models.Approval.created_at.desc()).all()


@app.post("/api/approvals/{approval_id}/decision", response_model=ApprovalRead, dependencies=[Depends(require_api_access)])
def decide_approval(approval_id: int, payload: ApprovalDecision, db: Session = Depends(get_db)):
    approval = db.get(models.Approval, approval_id)
    if not approval:
        raise HTTPException(status_code=404, detail="Approval not found")
    if approval.status != "Pending":
        raise HTTPException(status_code=409, detail="Approval has already been decided")
    approval.status = payload.decision
    approval.decision_note = payload.note
    db.add(models.AuditEvent(actor="human", event_type="approval.decided",
                             entity_type="approval", entity_id=str(approval.id),
                             details={"decision": payload.decision}))
    db.commit()
    db.refresh(approval)
    # Approval records intent only; it never automatically performs the external action.
    return approval
