"""API opsional. Tidak dipakai GitHub Actions/Pages — hanya untuk hosting server
(Render/Railway/Fly). Jalankan: uvicorn backend.api:app --reload"""
import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from cartoon_pipeline import run_episode

app = FastAPI(title="AI Studio Kartun")

os.makedirs("output", exist_ok=True)
app.mount("/output", StaticFiles(directory="output"), name="output")


class EpisodeReq(BaseModel):
    topic: str


@app.get("/")
def index():
    return FileResponse("web/index.html")


@app.post("/generate")
async def generate(req: EpisodeReq):
    await run_episode(topic=req.topic)
    return {"status": "done", "output": "/output/script.json"}
