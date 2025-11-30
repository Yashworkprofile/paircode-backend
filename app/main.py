from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.router.website import router as api_router
from app.websocket.manager import router as ws_router

app = FastAPI(title="PairCode Backend")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# REST API
app.include_router(api_router)

# WebSocket Endpoint
app.include_router(ws_router)


@app.get("/")
def home():
    return {"message": "PairCode Backend Running"}
