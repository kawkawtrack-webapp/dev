
import uvicorn
from main import app
import logging

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    logging.info("Starting server...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
