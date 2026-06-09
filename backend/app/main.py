"""Point d'entrée FastAPI — Dev A."""

from fastapi import FastAPI

app = FastAPI(title="Archia", version="0.1.0")


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
