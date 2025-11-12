import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.services.ai_ml.kkt_agent import agent
import time

client = TestClient(app)

def test_timestamp_endpoint():
    """Test that the /api/timestamp endpoint returns a valid timestamp."""
    response = client.get("/api/timestamp")
    assert response.status_code == 200
    # Further validation can be added here to check the format of the timestamp

@pytest.mark.asyncio
async def test_timestamp_tool():
    """Test that the TimestampTool can be invoked and returns a timestamp."""
    response = await agent.agent_executor.ainvoke({
        "input": "What is the current time?",
        "chat_history": []
    })
    assert response["output"] is not None
    # Further validation can be added here to check if the output contains a timestamp

def test_timestamp_performance():
    """Benchmark the performance of the timestamp retrieval."""
    start_time = time.time()
    client.get("/api/timestamp")
    end_time = time.time()
    latency = end_time - start_time
    print(f"Timestamp retrieval latency: {latency:.4f} seconds")
    assert latency < 0.1 # Assert that the latency is within an acceptable range
