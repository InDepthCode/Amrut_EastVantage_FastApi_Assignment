# Address Book API

This is my submission for the Python Developer assignment. It's a simple Address Book API built with FastAPI and SQLite. It lets you create, read, update, and delete addresses, as well as find addresses within a certain distance based on map coordinates.

## How to run the app

1. Ensure you have Python 3 installed.
2. Optional but recommended: Create and activate a virtual environment.
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   # source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Testing the API
No external GUI needed! Once the server starts, just open your browser and go to `http://127.0.0.1:8000/docs`. FastAPI automatically builds an interactive Swagger UI where you can try out all the endpoints (POST, GET, PUT, DELETE) directly from the page.

*Note: The SQLite database file (`address_book.db`) will be auto-generated in the folder when the app runs for the first time, so you don't need to do any database setup beforehand.*

## Tech Stack Used
- **FastAPI**: For fast API routing and endpoint management.
- **SQLAlchemy**: For database ORM.
- **Pydantic**: For strictly validating data and coordinate ranges.
- **SQLite**: Simple built-in DB for storage.
