# RepoMind

RepoMind is a FastAPI-based backend application.

## Prerequisites

- Python 3.9+

## Setup Instructions

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI development server:**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Verify the API:**
   - Open your browser and navigate to the health check endpoint: `http://127.0.0.1:8000/health`
   - Access the interactive API documentation (Swagger UI): `http://127.0.0.1:8000/docs`
