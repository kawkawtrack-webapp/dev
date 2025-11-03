import uvicorn
import logging
import argparse
import os
import sys

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.main import app, engine
from backend.config import DATABASE_URL
from sqlalchemy import create_engine

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the FastAPI server.")
    parser.add_argument("--db-url", type=str, help="Database URL to connect to.")
    parser.add_argument("--port", type=int, default=8000, help="Port to run the server on.")
    args = parser.parse_args()

    db_url = args.db_url if args.db_url else DATABASE_URL
    
    # Update the engine with the new database URL
    engine.url = create_engine(db_url).url

    logging.basicConfig(level=logging.INFO)
    logging.info(f"Starting server with database: {engine.url}")
    uvicorn.run("backend.main:app", host="0.0.0.0", port=args.port, reload=True)