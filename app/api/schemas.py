from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime

# Base schemas
class CompanyBase(BaseModel):
    name: str = Field(..., description="Company name")
    domain: Optional[str] = Field(None, description="Company domain")
    api_documentation_url: Optional[str] = Field(None, description="API documentation URL")
    github_org: Optional[str] = Field(None, description="GitHub organization")
    twitter_handle: Optional[str] = Field(None, description="Twitter handle")
    discord_invite: Optional[str] = Field(None, description="Discord invite URL")
    knowledge_base_config: Optional[Dict[str, Any]] = Field(None, description="Knowledge base configuration")

class CompanyCreate(CompanyBase):
    pass

class CompanyResponse(CompanyBase):
    id: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class AgentBase(BaseModel):
    agent_type: str = Field(..., description="Type of agent (social, demo, issue, event)")
    name: str = Field(..., description="Agent name")
    description: Optional[str] = Field(None, description="Agent description")
    is_active: bool = Field(True, description="Whether agent is active")
    config: Optional[Dict[str, Any]] = Field(None, description="Agent-specific configuration")

class AgentCreate(AgentBase):
    pass

class AgentResponse(AgentBase):
    id: str
    company_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class EventBase(BaseModel):
    event_type: str = Field(..., description="Type of event (webhook, scheduled, manual)")
    source: Optional[str] = Field(None, description="Event source (github, twitter, reddit, discord)")
    source_id: Optional[str] = Field(None, description="External ID from source")
    payload: Optional[Dict[str, Any]] = Field(None, description="Raw event data")
    priority: int = Field(1, ge=1, le=5, description="Event priority (1-5)")
    agent_id: Optional[str] = Field(None, description="Associated agent ID")

class EventCreate(EventBase):
    company_id: str = Field(..., description="Company ID")

class EventResponse(EventBase):
    id: str
    company_id: str
    status: str
    created_at: datetime
    processed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class ResponseBase(BaseModel):
    response_type: str = Field(..., description="Type of response (tweet, comment, issue, demo)")
    platform: Optional[str] = Field(None, description="Platform (twitter, reddit, discord, github)")
    content: str = Field(..., description="Response content")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Platform-specific metadata")
    status: str = Field("draft", description="Response status")
    external_id: Optional[str] = Field(None, description="ID from external platform")

class ResponseCreate(ResponseBase):
    company_id: str = Field(..., description="Company ID")
    event_id: Optional[str] = Field(None, description="Associated event ID")

class ResponseResponse(ResponseBase):
    id: str
    company_id: str
    event_id: Optional[str] = None
    created_at: datetime
    sent_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Knowledge base schemas
class KnowledgeDocumentBase(BaseModel):
    title: str = Field(..., description="Document title")
    content: str = Field(..., description="Document content")
    document_type: Optional[str] = Field(None, description="Document type (api_doc, tutorial, faq, changelog)")
    source_url: Optional[str] = Field(None, description="Source URL")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Document metadata")

class KnowledgeDocumentCreate(KnowledgeDocumentBase):
    company_id: str = Field(..., description="Company ID")

class KnowledgeDocumentResponse(KnowledgeDocumentBase):
    id: str
    company_id: str
    embedding_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Demo schemas
class DemoBase(BaseModel):
    title: str = Field(..., description="Demo title")
    description: Optional[str] = Field(None, description="Demo description")
    demo_type: Optional[str] = Field(None, description="Demo type (streamlit, vercel, github)")
    repository_url: Optional[str] = Field(None, description="Repository URL")
    live_url: Optional[str] = Field(None, description="Live demo URL")
    code_content: Optional[Dict[str, Any]] = Field(None, description="Structured code files")

class DemoCreate(DemoBase):
    company_id: str = Field(..., description="Company ID")

class DemoResponse(DemoBase):
    id: str
    company_id: str
    deployment_status: str
    created_at: datetime
    deployed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Analytics schemas
class AnalyticsBase(BaseModel):
    metric_name: str = Field(..., description="Metric name")
    metric_value: float = Field(..., description="Metric value")
    metric_type: Optional[str] = Field(None, description="Metric type (counter, gauge, histogram)")
    tags: Optional[Dict[str, Any]] = Field(None, description="Key-value tags")

class AnalyticsCreate(AnalyticsBase):
    company_id: str = Field(..., description="Company ID")

class AnalyticsResponse(AnalyticsBase):
    id: str
    company_id: str
    timestamp: datetime
    
    class Config:
        from_attributes = True

# Webhook schemas
class WebhookPayload(BaseModel):
    event_type: str
    source: str
    source_id: Optional[str] = None
    payload: Dict[str, Any]
    company_id: str

class WebhookResponse(BaseModel):
    status: str
    message: str
    event_id: Optional[str] = None

# Agent execution schemas
class AgentExecutionRequest(BaseModel):
    agent_id: str
    event_id: Optional[str] = None
    manual_input: Optional[Dict[str, Any]] = Field(None, description="Manual input for agent")

class AgentExecutionResponse(BaseModel):
    execution_id: str
    agent_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    created_at: datetime 