# 🤖 Advanced AI Chatbot - Complete Documentation

## 📋 Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Architecture](#architecture)
6. [Advanced Features](#advanced-features)
7. [API Reference](#api-reference)
8. [Configuration](#configuration)
9. [Deployment](#deployment)
10. [Troubleshooting](#troubleshooting)

---

## Overview

**Advanced AI Chatbot v2.0** is a production-ready chatbot application built with Streamlit and OpenAI's GPT models. It features advanced memory management, multi-conversation support, knowledge base integration, analytics, plugin system, and more.

### Key Highlights

- 🎯 **Multiple OpenAI Models**: GPT-3.5 Turbo, GPT-4, GPT-4 Turbo
- 💾 **Conversation Memory**: Smart memory management with topic clustering
- 📚 **Knowledge Base**: Custom document storage and semantic search
- ❓ **FAQ System**: Built-in FAQ management with popularity tracking
- 📊 **Advanced Analytics**: Detailed conversation metrics and quality scoring
- 🔌 **Plugin System**: Extensible architecture for custom features
- 💬 **Multi-Conversation**: Manage multiple parallel conversations
- ⚙️ **Context Management**: Intelligent context window optimization

---

## Features

### Core Features

✅ **Real-time Streaming**: Stream responses as they're generated  
✅ **Conversation History**: Persistent chat history with timestamps  
✅ **Multiple Models**: Support for different OpenAI models  
✅ **Customizable Prompts**: 6 preset personas + custom options  
✅ **Temperature Control**: Adjust response creativity (0.0-2.0)  
✅ **Max Tokens**: Control response length  
✅ **Error Handling**: Comprehensive error recovery  

### Advanced Features

✨ **Conversation Memory**: Store and retrieve relevant past conversations  
✨ **Multi-Conversation Support**: Switch between multiple chat threads  
✨ **Knowledge Base**: Store and search custom documents  
✨ **FAQ Management**: Create and manage FAQ entries  
✨ **Analytics Dashboard**: Track conversation metrics and quality  
✨ **Plugin System**: Extend functionality with plugins  
✨ **Context Manager**: Maintain conversation context  
✨ **Response Ranking**: Score response quality  

---

## Installation

### Prerequisites

- Python 3.8+
- OpenAI API key
- pip package manager

### Step 1: Clone Repository

```bash
git clone https://github.com/Fireboy190513/chatbot.git
cd chatbot
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Set Up Environment Variables

```bash
# Create .env file
cp .env.example .env

# Edit .env and add your OpenAI API key
export OPENAI_API_KEY="sk-your-api-key-here"
```

### Step 4: Run Application

**Basic Version:**
```bash
streamlit run streamlit_app.py
```

**Advanced Version:**
```bash
streamlit run advanced_app.py
```

---

## Usage

### Basic Chat

1. **Enter API Key**: Add your OpenAI API key in the sidebar
2. **Select Model**: Choose between available models
3. **Chat**: Type your message and get instant responses

### Advanced Features

#### Conversation Memory

Memory automatically stores conversation pairs and retrieves relevant context:

```python
from advanced_features import ConversationMemory

memory = ConversationMemory()
memory.add_memory("What is Python?", "Python is a programming language...")
relevant = memory.get_relevant_memories("programming languages")
```

#### Knowledge Base

Store and search custom documents:

```python
from knowledge_base import KnowledgeBase

kb = KnowledgeBase()
kb.add_document("Python Guide", "Python is...", category="technical")
results = kb.search_documents("Python programming")
```

#### Multi-Conversation

Manage multiple conversation threads:

```python
from multi_conversation import ConversationManager

manager = ConversationManager()
conv_id = manager.create_conversation("New Chat", system_prompt)
manager.switch_conversation(conv_id)
```

#### Analytics

Track conversation quality and metrics:

```python
from advanced_features import ConversationAnalytics

analytics = ConversationAnalytics()
analytics.record_message("Hello", "user")
summary = analytics.get_analytics_summary()
quality_score = analytics.get_conversation_quality_score()
```

#### Plugins

Extend functionality with plugins:

```python
from plugins_system import PluginManager, WebSearchPlugin

pm = PluginManager()
pm.register_plugin(WebSearchPlugin())
result = pm.execute_plugin("Web Search", query="latest news")
```

---

## Architecture

### Module Structure

```
chatbot/
├── streamlit_app.py           # Basic web interface
├── advanced_app.py            # Advanced multi-feature interface
├── config.py                  # Configuration management
├── utils.py                   # Utility functions
├── advanced_features.py       # Memory, analytics, context management
├── knowledge_base.py          # Knowledge base and FAQ system
├── multi_conversation.py      # Multi-conversation management
├── plugins_system.py          # Plugin architecture
└── requirements.txt           # Dependencies
```

### Class Hierarchy

```
ConversationMemory
├── add_memory()
├── get_relevant_memories()
└── get_summary()

ConversationAnalytics
├── record_message()
├── get_analytics_summary()
└── get_conversation_quality_score()

ContextManager
├── add_context()
├── get_context()
└── optimize_context_window()

KnowledgeBase
├── add_document()
├── search_documents()
└── get_statistics()

ConversationManager
├── create_conversation()
├── switch_conversation()
└── list_conversations()

PluginManager
├── register_plugin()
├── execute_plugin()
└── trigger_hook()
```

---

## Advanced Features

### 1. Conversation Memory

**Purpose**: Store conversation history and retrieve relevant context automatically

**Features**:
- Topic-based clustering
- Similarity scoring
- Automatic old memory cleanup
- Memory export

**Usage**:
```python
memory = ConversationMemory(max_memory_items=100)
memory.add_memory(user_input, bot_response, topic="python")
relevant = memory.get_relevant_memories("python programming", limit=5)
```

### 2. Multi-Conversation Support

**Purpose**: Manage multiple independent conversation threads

**Features**:
- Switch between conversations
- Search across conversations
- Export all conversations
- Conversation statistics

**Usage**:
```python
manager = ConversationManager()
conv_id = manager.create_conversation("Topic A")
manager.switch_conversation(conv_id)
manager.list_conversations(sort_by="updated_at")
```

### 3. Knowledge Base

**Purpose**: Store and retrieve custom documents with semantic search

**Features**:
- Category-based organization
- Word indexing
- Relevance scoring
- Document metadata

**Usage**:
```python
kb = KnowledgeBase()
kb.add_document("Guide", "Content...", category="guides")
results = kb.search_documents("search query", category="guides")
```

### 4. FAQ Management

**Purpose**: Create and manage frequently asked questions

**Features**:
- Tag-based organization
- Popularity tracking
- Search functionality
- View counting

**Usage**:
```python
faq = FAQ()
faq.add_faq("Question?", "Answer...", tags=["general"])
results = faq.search_faqs("query")
```

### 5. Analytics Dashboard

**Purpose**: Track conversation metrics and quality

**Metrics**:
- Message count and length
- Response time
- User satisfaction
- Topic distribution
- Quality scores

**Usage**:
```python
analytics = ConversationAnalytics()
summary = analytics.get_analytics_summary()
quality = analytics.get_conversation_quality_score()
```

### 6. Plugin System

**Purpose**: Extend chatbot functionality

**Available Plugins**:
- Web Search
- Code Execution
- File Handler

**Custom Plugin**:
```python
from plugins_system import Plugin

class CustomPlugin(Plugin):
    def execute(self, *args, **kwargs):
        # Custom logic
        pass
```

### 7. Context Manager

**Purpose**: Maintain and optimize conversation context

**Features**:
- Context storage with priority
- Context window optimization
- Context retrieval by key

**Usage**:
```python
context = ContextManager()
context.add_context("user_name", "John", priority=1)
value = context.get_context("user_name")
```

### 8. Response Ranker

**Purpose**: Score and rank response quality

**Scores**:
- Relevance score
- Length score
- Overall quality score

**Usage**:
```python
from advanced_features import ResponseRanker

score = ResponseRanker.calculate_relevance_score(response, query)
quality = ResponseRanker.calculate_overall_score(response, query)
```

---

## API Reference

### ConversationMemory

```python
class ConversationMemory:
    def add_memory(user_input: str, bot_response: str, topic: str) -> None
    def get_relevant_memories(query: str, limit: int, topic: str) -> List[Dict]
    def get_summary() -> Dict[str, Any]
    def export_memories() -> str
    def clear_old_memories(days: int) -> int
```

### ConversationAnalytics

```python
class ConversationAnalytics:
    def record_message(content: str, role: str, topic: str, response_time: float) -> None
    def get_analytics_summary() -> Dict[str, Any]
    def get_conversation_quality_score() -> float
```

### KnowledgeBase

```python
class KnowledgeBase:
    def add_document(title: str, content: str, category: str) -> int
    def search_documents(query: str, category: str, limit: int) -> List[Dict]
    def get_statistics() -> Dict[str, Any]
    def remove_document(doc_id: int) -> bool
```

### ConversationManager

```python
class ConversationManager:
    def create_conversation(title: str, system_prompt: str) -> str
    def get_conversation(conv_id: str) -> Optional[Conversation]
    def switch_conversation(conv_id: str) -> bool
    def list_conversations(sort_by: str) -> List[Dict]
    def search_conversations(query: str) -> List[Dict]
    def export_conversations() -> str
```

---

## Configuration

### Environment Variables

```bash
# .env file
OPENAI_API_KEY=sk-your-key-here
STREAMLIT_SERVER_PORT=8501
LOG_LEVEL=INFO
```

### Streamlit Configuration

Edit `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#FFFFFF"
font = "sans serif"

[server]
port = 8501
headless = true
```

### Application Settings

Edit `config.py`:

```python
OPENAI_MODELS = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"]
DEFAULT_MODEL = "gpt-3.5-turbo"
TEMPERATURE_DEFAULT = 0.7
MAX_TOKENS_DEFAULT = 2000
```

---

## Deployment

### Streamlit Cloud

1. Push to GitHub
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)
3. Click "New app" and connect repository
4. Add `OPENAI_API_KEY` in Secrets
5. Deploy!

### Docker

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501
CMD ["streamlit", "run", "advanced_app.py"]
```

### AWS Lambda

```bash
# Package for Lambda
pip install -r requirements.txt -t ./package
cd package && zip -r ../lambda_function.zip . && cd ..
zip lambda_function.zip advanced_app.py config.py utils.py advanced_features.py knowledge_base.py multi_conversation.py plugins_system.py
```

### Google Cloud Run

```bash
gcloud run deploy chatbot \
  --source . \
  --platform managed \
  --region us-central1 \
  --set-env-vars OPENAI_API_KEY=sk-your-key
```

---

## Troubleshooting

### Common Issues

#### 1. "Invalid API Key"
- Check API key in .env file
- Verify key hasn't expired
- Regenerate key on OpenAI platform

#### 2. "Rate Limited"
- Wait before making new requests
- Upgrade OpenAI plan for higher limits
- Implement request queuing

#### 3. "Context Length Exceeded"
- Reduce max_tokens
- Clear conversation history
- Enable context optimization

#### 4. "Out of Memory"
- Reduce max_memory_items in ConversationMemory
- Clear old memories regularly
- Reduce knowledge base size

#### 5. "Plugin Not Found"
- Verify plugin name matches exactly
- Check plugin is registered
- Ensure plugin is enabled

### Debug Mode

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug("Debug message")
```

---

## Performance Tips

1. **Memory Management**
   - Clear old memories periodically
   - Use memory limits
   - Archive old conversations

2. **Model Selection**
   - Use GPT-3.5 for speed
   - Use GPT-4 for quality
   - Cache responses when possible

3. **Context Optimization**
   - Keep context window reasonable
   - Use context manager effectively
   - Archive old messages

4. **Knowledge Base**
   - Index frequently searched documents
   - Keep documents concise
   - Use clear categorization

---

## Future Enhancements

- [ ] Voice input/output
- [ ] Image generation
- [ ] Web search integration
- [ ] Code execution sandbox
- [ ] Real-time collaboration
- [ ] User authentication
- [ ] Advanced RAG system
- [ ] Model fine-tuning

---

## Support & Contributing

For issues, questions, or contributions:

1. **Issues**: [GitHub Issues](https://github.com/Fireboy190513/chatbot/issues)
2. **Discussions**: [GitHub Discussions](https://github.com/Fireboy190513/chatbot/discussions)
3. **PRs**: Submit pull requests with improvements

---

## License

This project is licensed under Apache License 2.0 - see [LICENSE](LICENSE) file

---

## Changelog

### v2.0 (Current)
- Added conversation memory with topic clustering
- Implemented multi-conversation support
- Built knowledge base and FAQ systems
- Added comprehensive analytics
- Implemented plugin architecture
- Added context manager
- Created response ranker

### v1.0
- Basic chat interface
- Multiple model support
- Customizable system prompts
- Simple conversation history

---

**Made with ❤️ using Streamlit and OpenAI**
