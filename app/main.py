
import sys
from pathlib import Path

import uvicorn
from fastapi import FastAPI

import app.api.v1.apis as api_v1

# Add the backend directory to Python path
backend_path = str(Path(__file__).parent.parent)
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)


app = FastAPI()
app.include_router(api_v1.router)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    try:
        uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
    except Exception as e:
        print(f"Error starting the server: {e}")
