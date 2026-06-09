"""Routes documents (upload, metadata, WS jobs) — Dev A."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/documents", tags=["documents"])

# TODO Phase 1 : POST upload, GET /:id, PATCH metadata, WebSocket /ws/jobs/{job_id}
