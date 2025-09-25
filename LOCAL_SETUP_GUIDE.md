# Mem0 Local Setup Guide - No API Keys Required!

## Overview

Mem0 now works completely locally by default! You no longer need OpenAI API keys or any external API services to get started. This guide explains the new local-first approach and how to set it up.

## 🎯 What Changed

### Before (API-dependent)
- **Default LLM**: OpenAI GPT models
- **Default Embedder**: OpenAI text-embedding models  
- **Required**: `OPENAI_API_KEY` environment variable
- **Result**: Failed without API key, sent data to external servers

### After (Local-first)
- **Default LLM**: Ollama (runs locally)
- **Default Embedder**: Ollama (runs locally)
- **Required**: Local Ollama installation only
- **Result**: Works without any API keys, keeps data private

## 🚀 Quick Start (Local Setup)

### 1. Install Ollama
```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Or download from https://ollama.ai/download
```

### 2. Pull Required Models
```bash
# Default LLM model (you can use smaller models for development)
ollama pull llama3.1:8b

# Default embedding model
ollama pull nomic-embed-text:latest
```

### 3. Install and Use Mem0
```bash
pip install mem0ai
```

```python
from mem0 import Memory

# This now works without any configuration or API keys!
memory = Memory()

# Add memories
memory.add("I love hiking and outdoor activities", user_id="user123")

# Search memories  
results = memory.search("What does the user like to do?", user_id="user123")
print(results)
```

That's it! No API keys, no external dependencies.

## 🎛️ Configuration Options

### Default Configuration (Local)
```python
from mem0 import Memory

# Uses these defaults:
# - LLM: Ollama with llama3.1:70b
# - Embedder: Ollama with nomic-embed-text
# - Vector Store: Qdrant (local)
memory = Memory()
```

### Custom Local Configuration
```python
from mem0 import Memory

config = {
    "llm": {
        "provider": "ollama",
        "config": {
            "model": "llama3.1:8b",  # Use smaller model for development
            "temperature": 0.1,
            "max_tokens": 2000,
        }
    },
    "embedder": {
        "provider": "ollama",
        "config": {
            "model": "nomic-embed-text:latest",
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "collection_name": "my_memories",
            "host": "localhost",
            "port": 6333,
            "embedding_model_dims": 768,
        }
    }
}

memory = Memory.from_config(config)
```

### Still Want to Use OpenAI?
```python
config = {
    "llm": {
        "provider": "openai",
        "config": {
            "model": "gpt-4o-mini",
            "api_key": "your-api-key"  # or set OPENAI_API_KEY
        }
    },
    "embedder": {
        "provider": "openai", 
        "config": {
            "model": "text-embedding-3-small",
            "api_key": "your-api-key"
        }
    }
}

memory = Memory.from_config(config)
```

## 🔧 Troubleshooting

### Common Issues

**Error: "Connection refused to localhost:11434"**
- Solution: Make sure Ollama is running: `ollama serve`

**Error: "Model not found"**  
- Solution: Pull the model: `ollama pull llama3.1:8b`

**Error: "Collection not found" or Qdrant errors**
- Solution: Install Qdrant locally or use in-memory vector store:
  ```bash
  docker run -p 6333:6333 qdrant/qdrant
  ```

**Slow performance**
- Use smaller models for development:
  ```bash
  ollama pull llama3.1:8b      # Instead of 70b
  ollama pull nomic-embed-text  # Lightweight embeddings
  ```

### Alternative Vector Stores

If you don't want to set up Qdrant:

```python
# Use ChromaDB (easier setup)
config = {
    "vector_store": {
        "provider": "chroma",
        "config": {
            "collection_name": "my_memories",
            "path": "./chroma_db"
        }
    }
}

# Or use in-memory (for testing only)
config = {
    "vector_store": {
        "provider": "memory", 
        "config": {
            "collection_name": "test_memories"
        }
    }
}
```

## 🌟 Benefits of Local Setup

### Privacy & Security
- ✅ All data stays on your machine
- ✅ No external API calls
- ✅ Complete control over your data
- ✅ GDPR/compliance friendly

### Cost & Performance  
- ✅ No per-token charges
- ✅ No rate limits
- ✅ Works offline
- ✅ Predictable performance

### Development Experience
- ✅ No API key management
- ✅ Faster iteration cycles
- ✅ No network dependencies in tests
- ✅ Consistent development environment

## 🔄 Migration Guide

### For Existing Users
Your existing code will continue to work unchanged. The defaults only affect new users who don't specify a configuration.

```python
# This still works exactly as before
config = {
    "llm": {"provider": "openai"},
    "embedder": {"provider": "openai"}
}
memory = Memory.from_config(config)
```

### For New Users
You can now start using Mem0 immediately without any API keys:

```python
# This now works out of the box!
from mem0 import Memory
memory = Memory()
```

## 📚 Examples

See the `/examples/misc/` directory for complete examples:

- `complete_local_setup.py` - Comprehensive local setup with all features
- `simple_no_openai.py` - Minimal example without API keys  
- `no_api_keys_demo.py` - Demonstration of the new functionality

## 🤝 Contributing

If you encounter issues with the local setup or have suggestions for improvement, please:

1. Check the troubleshooting section above
2. Open an issue on GitHub with:
   - Your OS and setup details
   - Ollama version (`ollama --version`)
   - Complete error messages
   - Minimal reproduction code

## 📈 What's Next

Future improvements planned:
- [ ] Automatic model downloading
- [ ] Performance benchmarks for different model sizes
- [ ] More local vector store options
- [ ] Docker compose setup for complete local stack
- [ ] Integration with other local LLM providers

---

**Happy local development with Mem0!** 🎉