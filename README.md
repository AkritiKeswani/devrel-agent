# DevRel Agent: AI-Powered Developer Relations Platform

An event-driven AI agent that serves as a complete DevRel professional for AI startups, handling the full spectrum of developer relations work - from social media management to demo creation to community engagement.

## 🚀 Quick Start

```bash
# Clone and setup
git clone <repository>
cd devrel-agent

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your API keys

# Run the development server
python -m uvicorn app.main:app --reload
```

## 📋 Project Structure

```
devrel-agent/
├── app/
│   ├── agents/           # Agent implementations
│   ├── core/            # Core functionality
│   ├── mcp/             # MCP server layer
│   ├── knowledge/       # Knowledge base management
│   ├── triggers/        # Event-driven triggers
│   └── api/            # FastAPI endpoints
├── config/              # Configuration files
├── tests/              # Test suite
├── docker/             # Docker configurations
└── docs/              # Documentation
```

## 🎯 Current Status: Phase 1 - Foundation

**Implemented:**
- ✅ Project structure and core architecture
- ✅ FastAPI application setup
- ✅ Basic agent orchestration
- ✅ Vector database integration (Pinecone)
- ✅ MCP server foundation
- ✅ Webhook infrastructure

**In Progress:**
- 🔄 Social media monitoring
- 🔄 Knowledge base ingestion pipeline
- 🔄 Basic agent implementations

## 🛠️ Tech Stack

- **Backend:** Python/FastAPI
- **Knowledge Base:** Pinecone Vector Database
- **ML Pipeline:** daft.io (planned)
- **Deployment:** Docker
- **Integrations:** GitHub, Twitter, Reddit, Discord APIs

## 📊 Business Model

- **Pricing:** $8K-20K/month per company
- **Target:** AI startups with $1M+ ARR
- **Value:** 80% of DevRel value at 20% of cost

## 🎯 Success Metrics

- Developer sign-ups and API adoption
- Community engagement rates
- Response time and content quality scores
- Customer retention and satisfaction

## 📝 License

MIT License - see LICENSE file for details 