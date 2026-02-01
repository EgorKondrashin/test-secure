from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

from src.config import settings

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def api_key_auth(api_key: str = Depends(api_key_header)) -> None:
    if api_key != settings.API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")
