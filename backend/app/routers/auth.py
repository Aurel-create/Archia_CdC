"""Routes authentification — Dev A."""

from fastapi import APIRouter

router = APIRouter(prefix="/v1/auth", tags=["auth"])

# TODO Phase 2 : login, mfa/verify, mfa/setup, refresh, logout
