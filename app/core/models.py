from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON, ForeignKey, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Company(Base):
    """Company/Organization model"""
    __tablename__ = "companies"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    domain = Column(String(255), unique=True)
    api_documentation_url = Column(String(500))
    github_org = Column(String(255))
    twitter_handle = Column(String(255))
    discord_invite = Column(String(500))
    knowledge_base_config = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    agents = relationship("Agent", back_populates="company")
    events = relationship("Event", back_populates="company")
    responses = relationship("Response", back_populates="company")

class Agent(Base):
    """Agent model for different DevRel agent types"""
    __tablename__ = "agents"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    agent_type = Column(String(50), nullable=False)  # social, demo, issue, event
    name = Column(String(255), nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    config = Column(JSON)  # Agent-specific configuration
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="agents")
    events = relationship("Event", back_populates="agent")

class Event(Base):
    """Event model for tracking triggers and actions"""
    __tablename__ = "events"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    agent_id = Column(String, ForeignKey("agents.id"))
    event_type = Column(String(50), nullable=False)  # webhook, scheduled, manual
    source = Column(String(100))  # github, twitter, reddit, discord
    source_id = Column(String(255))  # External ID from source
    payload = Column(JSON)  # Raw event data
    status = Column(String(50), default="pending")  # pending, processing, completed, failed
    priority = Column(Integer, default=1)  # 1-5, higher is more important
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True))
    
    # Relationships
    company = relationship("Company", back_populates="events")
    agent = relationship("Agent", back_populates="events")
    responses = relationship("Response", back_populates="event")

class Response(Base):
    """Response model for tracking agent responses"""
    __tablename__ = "responses"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    event_id = Column(String, ForeignKey("events.id"))
    response_type = Column(String(50), nullable=False)  # tweet, comment, issue, demo
    platform = Column(String(50))  # twitter, reddit, discord, github
    content = Column(Text, nullable=False)
    metadata = Column(JSON)  # Platform-specific metadata
    status = Column(String(50), default="draft")  # draft, sent, failed
    external_id = Column(String(255))  # ID from external platform
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    sent_at = Column(DateTime(timezone=True))
    
    # Relationships
    company = relationship("Company", back_populates="responses")
    event = relationship("Event", back_populates="responses")

class KnowledgeDocument(Base):
    """Knowledge base document model"""
    __tablename__ = "knowledge_documents"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    document_type = Column(String(50))  # api_doc, tutorial, faq, changelog
    source_url = Column(String(500))
    embedding_id = Column(String(255))  # Pinecone vector ID
    metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Demo(Base):
    """Demo project model"""
    __tablename__ = "demos"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    demo_type = Column(String(50))  # streamlit, vercel, github
    repository_url = Column(String(500))
    live_url = Column(String(500))
    code_content = Column(JSON)  # Structured code files
    deployment_status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    deployed_at = Column(DateTime(timezone=True))

class Analytics(Base):
    """Analytics model for tracking metrics"""
    __tablename__ = "analytics"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    company_id = Column(String, ForeignKey("companies.id"), nullable=False)
    metric_name = Column(String(100), nullable=False)
    metric_value = Column(Float, nullable=False)
    metric_type = Column(String(50))  # counter, gauge, histogram
    tags = Column(JSON)  # Key-value tags
    timestamp = Column(DateTime(timezone=True), server_default=func.now()) 