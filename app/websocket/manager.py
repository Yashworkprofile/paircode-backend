from fastapi import WebSocket, APIRouter
from app.router.website import ROOMS
import json

router = APIRouter()

clients = {}  # roomId → [websocket1, websocket2, websocket3]


@router.websocket("/ws/{roomId}")
async def websocket_endpoint(websocket: WebSocket, roomId: str):
    await websocket.accept()

    # Initialize room structures
    if roomId not in clients:
        clients[roomId] = []

    if roomId not in ROOMS:
        ROOMS[roomId] = {"code": "", "filename": "main.py"}

    # Add this client
    clients[roomId].append(websocket)

    # Get room data
    room_data = ROOMS.get(roomId, {"code": "", "filename": "main.py"})
    current_code = room_data.get("code", "") if isinstance(room_data, dict) else room_data
    filename = room_data.get("filename", "main.py") if isinstance(room_data, dict) else "main.py"

    # Send initial state with filename
    await websocket.send_text(json.dumps({
        "type": "init",
        "code": current_code,
        "filename": filename
    }))

    try:
        while True:
            # Receive message from client
            message = await websocket.receive_text()

            try:
                data = json.loads(message)
            except:
                print("Invalid message received:", message)
                continue

            # Handle code change
            if data.get("type") == "code_change":
                new_code = data.get("code", "")
                
                # Update room data
                if isinstance(ROOMS[roomId], dict):
                    ROOMS[roomId]["code"] = new_code
                else:
                    # Migrate old format
                    ROOMS[roomId] = {"code": new_code, "filename": "main.py"}

                # Broadcast to all OTHER clients (not the sender)
                broadcast = json.dumps({
                    "type": "code_update",
                    "code": new_code
                })

                for client in clients[roomId]:
                    if client != websocket:  # Don't send back to sender
                        try:
                            await client.send_text(broadcast)
                        except:
                            pass  # Skip disconnected clients

            # Handle filename update
            elif data.get("type") == "filename_update":
                new_filename = data.get("filename", "main.py")
                
                # Update room data
                if isinstance(ROOMS[roomId], dict):
                    ROOMS[roomId]["filename"] = new_filename
                else:
                    ROOMS[roomId] = {"code": ROOMS[roomId], "filename": new_filename}

                # Broadcast filename to all OTHER clients
                broadcast = json.dumps({
                    "type": "filename_update",
                    "filename": new_filename
                })

                for client in clients[roomId]:
                    if client != websocket:  # Don't send back to sender
                        try:
                            await client.send_text(broadcast)
                        except:
                            pass  # Skip disconnected clients

    except Exception:
        print(f"Client disconnected from room {roomId}.")

    finally:
        # Remove websocket safely
        if websocket in clients.get(roomId, []):
            clients[roomId].remove(websocket)
