"""
Complete Local Setup Example - Mem0 without OpenAI API Key

This example demonstrates how to use Mem0 completely locally using Ollama
for both LLM and embeddings, with no external API dependencies.

SETUP INSTRUCTIONS:
1. Install Ollama: https://ollama.ai/download
2. Pull required models:
   ollama pull llama3.1:8b
   ollama pull nomic-embed-text:latest
3. Install dependencies:
   pip install mem0ai ollama
4. Run this example:
   python examples/misc/complete_local_setup.py

Optional: Start Qdrant locally (or use in-memory vector store)
   docker run -p 6333:6333 qdrant/qdrant
"""

from mem0 import Memory

def create_local_config():
    """
    Creates a configuration that works entirely locally without any external API keys.
    Uses Ollama for both LLM and embeddings, with local vector storage.
    """
    return {
        "llm": {
            "provider": "ollama",
            "config": {
                "model": "llama3.1:8b",
                "temperature": 0.1,
                "max_tokens": 2000,
                "ollama_base_url": "http://localhost:11434",
            },
        },
        "embedder": {
            "provider": "ollama", 
            "config": {
                "model": "nomic-embed-text:latest",
                "ollama_base_url": "http://localhost:11434",
            },
        },
        "vector_store": {
            "provider": "qdrant",
            "config": {
                "collection_name": "local_memories",
                "host": "localhost",
                "port": 6333,
                "embedding_model_dims": 768,  # nomic-embed-text dimensions
            },
        },
    }

def demonstrate_local_memory():
    """
    Demonstrates various memory operations using only local resources.
    """
    print("🚀 Setting up Mem0 with complete local configuration...")
    
    # Initialize memory with local configuration
    config = create_local_config()
    memory = Memory.from_config(config)
    
    print("✅ Memory initialized successfully!")
    
    # Example user interactions
    user_id = "local_user"
    
    print("\n📝 Adding memories...")
    
    # Add various types of memories
    conversations = [
        [
            {"role": "user", "content": "I love hiking in the mountains on weekends"},
            {"role": "assistant", "content": "That sounds wonderful! Mountain hiking is great exercise and very peaceful."}
        ],
        [
            {"role": "user", "content": "I'm a vegetarian and prefer Italian cuisine"},
            {"role": "assistant", "content": "Italian cuisine has amazing vegetarian options like pasta primavera and margherita pizza!"}
        ],
        [
            {"role": "user", "content": "I work as a software engineer and specialize in Python"},
            {"role": "assistant", "content": "Python is an excellent language for software development. What kind of projects do you work on?"}
        ],
    ]
    
    for i, messages in enumerate(conversations, 1):
        result = memory.add(messages, user_id=user_id)
        print(f"Memory {i} added successfully")
    
    print("\n🔍 Searching memories...")
    
    # Search for specific information
    search_queries = [
        "What does the user like to do for recreation?",
        "What are the user's food preferences?", 
        "What is the user's profession?",
    ]
    
    for query in search_queries:
        print(f"\nQuery: {query}")
        results = memory.search(query, user_id=user_id)
        
        if results.get("results"):
            for result in results["results"]:
                print(f"  💭 {result['memory']}")
        else:
            print("  No results found")
    
    print("\n📚 Getting all memories...")
    all_memories = memory.get_all(user_id=user_id)
    
    if all_memories.get("results"):
        print(f"Total memories stored: {len(all_memories['results'])}")
        for i, mem in enumerate(all_memories["results"], 1):
            print(f"  {i}. {mem['memory']}")
    
    print("\n🎯 Key Benefits of This Local Setup:")
    print("  • Complete privacy - no data sent to external APIs")
    print("  • No API keys required")
    print("  • Full control over models and data")
    print("  • Cost-effective - no per-token charges")
    print("  • Works offline once models are downloaded")
    
    return memory

def test_advanced_features(memory, user_id="local_user"):
    """
    Test advanced features like memory updates and deletions.
    """
    print("\n🧪 Testing Advanced Features...")
    
    # Add a memory that we'll update later
    result = memory.add("I recently moved to San Francisco", user_id=user_id)
    if result.get("results"):
        memory_id = result["results"][0]["id"]
        print(f"Added memory with ID: {memory_id}")
        
        # Update the memory
        memory.update(memory_id, "I recently moved to Seattle and love the Pacific Northwest")
        print("Memory updated successfully")
        
        # Verify the update
        updated_memory = memory.get(memory_id)
        print(f"Updated memory: {updated_memory.get('memory', 'Not found')}")

def main():
    """
    Main function to run the complete local setup demonstration.
    """
    try:
        # Demonstrate basic functionality
        memory = demonstrate_local_memory()
        
        # Test advanced features
        test_advanced_features(memory)
        
        print("\n🎉 Local setup demonstration completed successfully!")
        print("\nThis setup proves that Mem0 can run completely independently")
        print("of OpenAI or any other external API services.")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("\nPlease install required dependencies:")
        print("  pip install mem0ai ollama")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure Ollama is installed and running")
        print("2. Pull required models: ollama pull llama3.1:8b && ollama pull nomic-embed-text:latest")
        print("3. Start Qdrant: docker run -p 6333:6333 qdrant/qdrant")
        print("4. Or modify the config to use a different vector store")

if __name__ == "__main__":
    main()