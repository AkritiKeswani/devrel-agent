from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import structlog
from app.core.database import get_db
from app.core.models import Company, Agent, Event, Response
from app.api.schemas import (
    CompanyCreate, CompanyResponse,
    AgentCreate, AgentResponse,
    EventCreate, EventResponse,
    ResponseCreate, ResponseResponse
)

logger = structlog.get_logger()

api_router = APIRouter()

# Company endpoints
@api_router.post("/companies", response_model=CompanyResponse, status_code=status.HTTP_201_CREATED)
async def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db)
):
    """Create a new company"""
    try:
        db_company = Company(**company.dict())
        db.add(db_company)
        db.commit()
        db.refresh(db_company)
        logger.info(f"Created company: {db_company.name}")
        return db_company
    except Exception as e:
        logger.error(f"Failed to create company: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/companies", response_model=List[CompanyResponse])
async def list_companies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List all companies"""
    companies = db.query(Company).offset(skip).limit(limit).all()
    return companies

@api_router.get("/companies/{company_id}", response_model=CompanyResponse)
async def get_company(
    company_id: str,
    db: Session = Depends(get_db)
):
    """Get a specific company"""
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

# Agent endpoints
@api_router.post("/companies/{company_id}/agents", response_model=AgentResponse, status_code=status.HTTP_201_CREATED)
async def create_agent(
    company_id: str,
    agent: AgentCreate,
    db: Session = Depends(get_db)
):
    """Create a new agent for a company"""
    # Verify company exists
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    try:
        db_agent = Agent(**agent.dict(), company_id=company_id)
        db.add(db_agent)
        db.commit()
        db.refresh(db_agent)
        logger.info(f"Created agent: {db_agent.name} for company: {company.name}")
        return db_agent
    except Exception as e:
        logger.error(f"Failed to create agent: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/companies/{company_id}/agents", response_model=List[AgentResponse])
async def list_agents(
    company_id: str,
    db: Session = Depends(get_db)
):
    """List all agents for a company"""
    agents = db.query(Agent).filter(Agent.company_id == company_id).all()
    return agents

# Event endpoints
@api_router.post("/events", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(
    event: EventCreate,
    db: Session = Depends(get_db)
):
    """Create a new event"""
    try:
        db_event = Event(**event.dict())
        db.add(db_event)
        db.commit()
        db.refresh(db_event)
        logger.info(f"Created event: {db_event.event_type} for company: {db_event.company_id}")
        return db_event
    except Exception as e:
        logger.error(f"Failed to create event: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/companies/{company_id}/events", response_model=List[EventResponse])
async def list_events(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List events for a company"""
    events = db.query(Event).filter(Event.company_id == company_id).offset(skip).limit(limit).all()
    return events

# Response endpoints
@api_router.post("/responses", response_model=ResponseResponse, status_code=status.HTTP_201_CREATED)
async def create_response(
    response: ResponseCreate,
    db: Session = Depends(get_db)
):
    """Create a new response"""
    try:
        db_response = Response(**response.dict())
        db.add(db_response)
        db.commit()
        db.refresh(db_response)
        logger.info(f"Created response: {db_response.response_type} for company: {db_response.company_id}")
        return db_response
    except Exception as e:
        logger.error(f"Failed to create response: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@api_router.get("/companies/{company_id}/responses", response_model=List[ResponseResponse])
async def list_responses(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List responses for a company"""
    responses = db.query(Response).filter(Response.company_id == company_id).offset(skip).limit(limit).all()
    return responses

# Health and status endpoints
@api_router.get("/status")
async def get_status():
    """Get system status"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "components": {
            "database": "connected",
            "vector_db": "connected",
            "agents": "active"
        }
    } 