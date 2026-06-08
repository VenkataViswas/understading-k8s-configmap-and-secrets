from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ConfigMap & Secret Demo"}

@app.get("/config")
def get_config():
    return {
        "port": os.getenv("PORT"),
        "db_url": os.getenv("DB_URL")
    }

@app.get("/secret")
def get_secret():
    return {
        "username": os.getenv("DB_USERNAME"),
        "password": os.getenv("DB_PASSWORD")
    }

@app.get("/all")
def get_all():
    return {
        "configmap": {
            "port": os.getenv("PORT"),
            "db_url": os.getenv("DB_URL")
        },
        "secret": {
            "username": os.getenv("DB_USERNAME"),
            "password": os.getenv("DB_PASSWORD")
        }
    }

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port)
