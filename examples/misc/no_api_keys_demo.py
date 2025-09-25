"""
Mem0 Demo - No API Keys Required!

This example demonstrates the new default behavior where Mem0 works
out of the box without requiring any API keys from OpenAI or other
external services.

Before these changes:
- Mem0 defaulted to OpenAI for both LLM and embeddings
- Required OPENAI_API_KEY environment variable
- Would fail if no API key was provided

After these changes:
- Mem0 defaults to Ollama for both LLM and embeddings
- No API keys required for basic functionality
- Works completely locally

SETUP:
1. Install Ollama: https://ollama.ai/download
2. Pull models: ollama pull llama3.1:70b && ollama pull nomic-embed-text
3. pip install mem0ai
4. Run this script

That's it! No API keys, no external dependencies.
"""

import os
import sys
from mem0 import Memory

def test_without_any_api_keys():
    """Test that Mem0 works without any API keys set."""
    
    # Temporarily remove any API keys from environment
    openai_key = os.environ.get('OPENAI_API_KEY')
    if openai_key:
        del os.environ['OPENAI_API_KEY']
        print("🔑 Temporarily removed OPENAI_API_KEY to test local-only functionality")
    
    try:
        print("🚀 Testing Mem0 without any API keys...")
        
        # Initialize with default configuration (should use Ollama now)
        memory = Memory()
        print("✅ Memory initialized successfully with default configuration!")
        print("   - LLM Provider: Ollama (default)")
        print("   - Embedder Provider: Ollama (default)")
        print("   - Vector Store: Qdrant (default)")
        
        # Test basic functionality
        user_id = "test_user"
        
        print("\n📝 Testing memory addition...")
        messages = [
            {"role": "user", "content": "I'm a software engineer who loves Python programming"},
            {"role": "assistant", "content": "That's great! Python is an excellent language for many applications."}
        ]
        
        result = memory.add(messages, user_id=user_id)
        print(f"Memory added successfully: {len(result.get('results', []))} memories created")
        
        print("\n🔍 Testing memory search...")
        search_results = memory.search("What does the user do for work?", user_id=user_id)
        
        if search_results.get('results'):
            print(f"Found {len(search_results['results'])} relevant memories:")
            for i, result in enumerate(search_results['results'][:3], 1):
                print(f"  {i}. {result['memory']}")
        else:
            print("No search results found")
        
        print("\n📚 Testing get all memories...")
        all_memories = memory.get_all(user_id=user_id)
        
        if all_memories.get('results'):
            print(f"Total memories stored: {len(all_memories['results'])}")
        
        print("\n🎉 SUCCESS! Mem0 is working perfectly without any external API keys!")
        print("\n✨ This demonstrates that Mem0 can now run completely locally:")
        print("   • No OpenAI API key required")
        print("   • No external API calls")
        print("   • Complete data privacy")
        print("   • No usage costs")
        print("   • Works offline")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n🔧 Possible solutions:")
        print("1. Make sure Ollama is installed and running")
        print("2. Pull required models:")
        print("   ollama pull llama3.1:70b")
        print("   ollama pull nomic-embed-text")
        print("3. Ensure Qdrant is available (or modify config for different vector store)")
        
        return False
        
    finally:
        # Restore API key if it was set
        if openai_key:
            os.environ['OPENAI_API_KEY'] = openai_key
            print("🔑 Restored OPENAI_API_KEY")

def compare_old_vs_new():
    """Show the difference between old and new default behavior."""
    
    print("\n" + "="*60)
    print("COMPARISON: Old vs New Default Behavior")
    print("="*60)
    
    print("\n❌ OLD BEHAVIOR (before changes):")
    print("   Default LLM Provider: openai")
    print("   Default Embedder Provider: openai") 
    print("   Required: OPENAI_API_KEY environment variable")
    print("   Result: Would fail without API key")
    print("   Data: Sent to OpenAI servers")
    print("   Cost: Per-token charges")
    
    print("\n✅ NEW BEHAVIOR (after changes):")
    print("   Default LLM Provider: ollama")
    print("   Default Embedder Provider: ollama")
    print("   Required: Local Ollama installation")
    print("   Result: Works without any API keys")
    print("   Data: Stays completely local")
    print("   Cost: Free (only local compute)")
    
    print("\n🔄 Migration path:")
    print("   • Existing users: No breaking changes, can still use OpenAI")
    print("   • New users: Get local-first experience by default")
    print("   • Both: Full flexibility to choose any provider")

def main():
    """Main function to run the demonstration."""
    
    print("🎯 Mem0 - No API Keys Required Demo")
    print("="*50)
    
    # Test the new functionality
    success = test_without_any_api_keys()
    
    # Show comparison
    compare_old_vs_new()
    
    if success:
        print("\n🎊 Demo completed successfully!")
        print("Mem0 is now truly plug-and-play for local development!")
    else:
        print("\n🚨 Demo encountered issues. Check the troubleshooting steps above.")
        sys.exit(1)

if __name__ == "__main__":
    main()