# PairCode -Assignment Challenge

A lightweight real-time pair programming web application with collaborative code editing, WebSocket synchronization, and mock AI code suggestions.  
Built using **FastAPI (backend)** and **React + Vite (frontend)**.

---

## Overview

PairCode allows two or more users to:

- Join the same room  
- Edit code collaboratively in real time  
- Receive mock AI autocomplete suggestions  
- Sync the filename across all connected clients  

The purpose of this prototype is to demonstrate backend API design, WebSocket message broadcasting, a small rule-based autocomplete engine, and connecting a React editor to a FastAPI backend.

---

## Features

### Real-Time Collaboration
- Multiple users can edit simultaneously.
- WebSocket-based broadcasting ensures instant updates.

### Mock AI Autocomplete
A simple rule-based engine with suggestions for:

- Python  
- JavaScript  
- C++  
- Java  

Rules include:
- Arrays/list declarations  
- Loops  
- Conditionals  
- Print statements  
- Function templates  

### Room-Based Editing
- Each room stores its own code and filename.
- Fully in-memory for simplicity.

### Filename Synchronization
- Changing the filename updates it for all connected users.

---

## Backend Folder Structure
```
backend/
│
├── app/
│ ├── main.py # FastAPI initialization
│ ├── router/
│ │ ├── website.py # REST APIs (rooms, autocomplete)
│ │ └── manager.py # WebSocket handling
│ └── services/
│ └── mockai.py # Rule-based mock autocomplete
│
├── requirements.txt
└── README.md
```
##  2. Get Room Info

GET /rooms/{roomId}

Response

## WebSocket Specification
```
ws://localhost:8000/ws/{roomId}
```

## Messages sent by client
```
Code update
{
  "type": "code_change",
  "code": "print('Hello')"
}
```

## Filename update
```
{
  "type": "filename_update",
  "filename": "script.py"
}
```

## Messages sent by server
```
Initial state
{
  "type": "init",
  "code": "",
  "filename": "main.py"
}
```

## Code broadcast
```
{
  "type": "code_update",
  "code": "updated code"
}
```
## Autocomplete
```
POST /autocomplete

Request:

{
  "code": "print",
  "cursorPosition": 5,
  "language": "python/js/java/cpp"
}
```

## Filename broadcast
```
{
  "type": "filename_update",
  "filename": "app.js"
}
```
