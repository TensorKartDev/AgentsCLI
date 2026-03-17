import fastapi
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Agent Creation API is running"}

@app.post("/create-agent")
def create_agent(data: dict):
    # Here you would validate and save agent data
    return {"status": "success", "data": data}
