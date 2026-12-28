"""Small fictional streaming API used as the system under test."""

import json
import secrets
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

DATA = json.loads((Path(__file__).parent / "data.json").read_text(encoding="utf-8"))

app = FastAPI(title="Streaming QA Lab")
sessions: dict[str, dict] = {}


class Credentials(BaseModel):
    email: str
    password: str


def current_user(authorization: str = Header(default="")) -> dict:
    user = sessions.get(authorization.removeprefix("Bearer "))
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or missing token")
    return user


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/login")
def login(credentials: Credentials) -> dict:
    for user in DATA["users"]:
        if (user["email"], user["password"]) == (credentials.email, credentials.password):
            token = secrets.token_hex(16)
            sessions[token] = user
            return {"token": token, "plan": user["plan"]}
    raise HTTPException(status_code=401, detail="Wrong email or password")


@app.get("/catalog")
def catalog(search: str = "", limit: int = 10) -> dict:
    items = [t for t in DATA["titles"] if search.lower() in t["name"].lower()]
    return {"total": len(items), "items": items[:limit]}


@app.get("/titles/{title_id}/playback")
def playback(title_id: int, user: Annotated[dict, Depends(current_user)]) -> dict:
    title = next((t for t in DATA["titles"] if t["id"] == title_id), None)
    if title is None:
        raise HTTPException(status_code=404, detail="Title not found")
    if title["premium"] and user["plan"] != "premium":
        raise HTTPException(status_code=403, detail="Premium plan required")
    return {"title_id": title_id, "stream_url": f"https://stream.example.com/{title_id}.m3u8"}
