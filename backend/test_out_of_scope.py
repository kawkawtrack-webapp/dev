"""
Test script for out-of-scope handling in Agentix
"""
import sys
import os

# Add the backend directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.agents.agent_manager import AgentManager

def test_out_of_scope_queries():
    """Test various out-of-scope queries"""
    print("=" * 80)
    print("KawKaw Track - Agentix Out-of-Scope Test")
    print("=" * 80)
    
    agent_manager = AgentManager()
    
    # Test queries that should be classified as out-of-scope
    test_queries = [
        "What's the weather like today?",
        "How do I invest in stocks?",
        "What's the latest movie release?",
        "Can you help me with programming?",
        "What's the best travel destination?",
        "Tell me about politics",
        "How much does this phone cost?",
        "What's the capital of France?",
        "Can you help me with my homework?",
        "What's the latest news?"
    ]
    
    print("\n1. Testing Out-of-Scope Query Detection...")
    print("-" * 80)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\nTest {i}: '{query}'")
        try:
            result = agent_manager.route_query(query)
            print(f"✅ Response received")
            print(f"   Agent: {result.get('agent', 'Unknown')}")
            print(f"   Out of scope: {result.get('out_of_scope', False)}")
            print(f"   Redirect: {result.get('redirect', False)}")
            if result.get('message'):
                # Show first 100 characters of message
                message_preview = result['message'][:100] + "..." if len(result['message']) > 100 else result['message']
                print(f"   Message preview: {message_preview}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    print("\n2. Testing Health/Food/Fitness Queries (should NOT be out-of-scope)...")
    print("-" * 80)
    
    relevant_queries = [
        "I'm feeling stressed, can you help?",
        "What should I eat for breakfast?",
        "Can you suggest a workout routine?",
        "I have trouble sleeping",
        "How many calories in an apple?"
    ]
    
    for i, query in enumerate(relevant_queries, 1):
        print(f"\nTest {i}: '{query}'")
        try:
            result = agent_manager.route_query(query)
            print(f"✅ Response received")
            print(f"   Agent: {result.get('agent', 'Unknown')}")
            print(f"   Out of scope: {result.get('out_of_scope', False)}")
            print(f"   Should be False for relevant queries")
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    print("\n" + "=" * 80)
    print("Test completed!")
    print("=" * 80)

if __name__ == "__main__":
    test_out_of_scope_queries()