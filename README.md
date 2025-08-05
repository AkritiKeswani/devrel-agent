# DevRel Agent

An AI-powered platform for automated developer relations management.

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
│   ├── mcp/             # Data access layer
│   ├── knowledge/       # Knowledge management
│   ├── triggers/        # Event triggers
│   └── api/            # API endpoints
├── config/              # Configuration
├── tests/              # Test suite
├── docker/             # Docker configs
└── docs/              # Documentation
```

## 🎯 Current Status

**Phase 1 - Foundation** ✅
- Core architecture and API setup
- Database and knowledge base integration
- Basic agent framework

**Next:** Content generation and automation features

## 🛠️ Tech Stack

- **Backend:** Python/FastAPI
- **Database:** PostgreSQL
- **Vector Store:** Pinecone
- **Deployment:** Docker
- **Integrations:** GitHub, Twitter, Reddit, Discord

## 📝 License

MIT License 