from fastapi import APIRouter
from pydantic import BaseModel
import uuid

from app.services.mockai import get_suggestion

router = APIRouter()


ROOMS = {}  # roomId → {"code": "", "filename": "main.py"}
ROOM_FILES = {}  # roomId → filename (for backward compatibility)


#  CREATE ROOM
# -------------------------------
@router.post("/rooms")
def create_room():
    room_id = str(uuid.uuid4())[:6]
    ROOMS[room_id] = {"code": "", "filename": "main.py"}
    ROOM_FILES[room_id] = "main.py"
    return {"roomId": room_id}


#  GET ROOM INFO
# -------------------------------
@router.get("/rooms/{roomId}")
def get_room_info(roomId: str):
    if roomId not in ROOMS:
        return {"error": "Room not found"}
    
    room_data = ROOMS.get(roomId, {"code": "", "filename": "main.py"})
    filename = room_data.get("filename", ROOM_FILES.get(roomId, "main.py"))
    return {"filename": filename}



#  MOCK AI AUTOCOMPLETE
# -------------------------------
class AutoReq(BaseModel):
    code: str
    cursorPosition: int
    language: str

@router.post("/autocomplete")
def autocomplete(req: AutoReq):
    suggestion = get_suggestion(req.language, req.code)
    return {"suggestion": suggestion}
