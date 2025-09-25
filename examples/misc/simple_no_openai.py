"""
Simple Mem0 Usage Without OpenAI API Key

This example shows the simplest possible way to use Mem0 without requiring
any OpenAI API keys. It uses the new default configuration which uses Ollama
for both LLM and embeddings.

SETUP INSTRUCTIONS:
1. Install Ollama: https://ollama.ai/download
2. Pull required models (the default models):
   ollama pull llama3.1:70b
   ollama pull nomic-embed-text
3. Install mem0ai:
   pip install mem0ai
4. Run this example:
   python examples/misc/simple_no_openai.py

No API keys, no complex configuration needed!
"""

from mem0 import Memory

def main():
    """
    Demonstrate the simplest possible Mem0 usage without OpenAI.
    """
    print("🚀 Initializing Mem0 with default local configuration...")
    print("   (This will use Ollama by default - no API keys needed!)")
    
    # Initialize with default configuration (now uses Ollama by default)
    try:
        memory = Memory()
        print("✅ Memory initialized successfully!")
        
        # Simple memory operations
        user_id = "simple_user"
        
        print("\n📝 Adding a simple memory...")
        result = memory.add("I love reading science fiction books", user_id=user_id)
        print(f"Memory added: {result}")
        
        print("\n🔍 Searching for memories...")
        results = memory.search("What books does the user like?", user_id=user_id)
        
        if results.get("results"):
            for result in results["results"]:
                print(f"Found: {result['memory']}")
        else:
            print("No results found")
            
        print("\n🎉 Simple demo completed!")
        print("This proves Mem0 now works out-of-the-box without OpenAI API keys!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Make sure you have:")
        print("1. Ollama installed and running")
        print("2. Required models pulled: ollama pull llama3.1:70b && ollama pull nomic-embed-text")
        print("3. Or provide your own configuration if you prefer different models")

if __name__ == "__main__":
    main()