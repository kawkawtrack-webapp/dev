import httpx
from langchain.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field

class TimestampTool(BaseTool):
    name: str = "get_current_timestamp"
    description: str = "Gets the current server time in UTC."

    def _run(self, *args, **kwargs) -> str:
        """Use the tool."""
        try:
            with httpx.Client() as client:
                response = client.get("http://localhost:8000/api/timestamp")
                response.raise_for_status()  # Raise an exception for bad status codes
                return response.text
        except httpx.RequestError as e:
            return f"Error fetching timestamp: {e}"

    async def _arun(self, *args, **kwargs) -> str:
        """Use the tool asynchronously."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get("http://localhost:8000/api/timestamp")
                response.raise_for_status()
                return response.text
        except httpx.RequestError as e:
            return f"Error fetching timestamp: {e}"
