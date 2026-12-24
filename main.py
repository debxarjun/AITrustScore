"""Vercel entrypoint for the AITrustScore FastAPI application."""
from pathlib import Path
import sys

BACKEND_DIRECTORY = Path(__file__).resolve().parent / "backend"
sys.path.insert(0, str(BACKEND_DIRECTORY))

from app.main import app  # noqa: E402
