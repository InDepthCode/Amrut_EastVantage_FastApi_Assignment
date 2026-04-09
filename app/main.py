from fastapi import FastAPI
import logging

from . import models
from .database import engine
from .routers import addresses

# Set up logging for basic operations
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Create the SQLite tables
logger.info("Initializing Database...")
models.Base.metadata.create_all(bind=engine)

# Initialize the FastAPI App
app = FastAPI(
    title="Address Book API",
    description="A minimal Address Book application with geolocation filtering capabilities.",
    version="1.0.0",
)

# Include the endpoints router
app.include_router(addresses.router)

@app.get("/", tags=["Health"])
def root():
    """
    Root endpoint serving as a simple health check.
    """
    return {"message": "Welcome to the Address Book API. Visit /docs for Swagger documentation."}
