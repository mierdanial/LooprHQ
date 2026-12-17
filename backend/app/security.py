import secrets
from fastapi import Header, HTTPException
from .config import get_settings


def require_api_access(authorization: str | None = Header(default=None)):
    settings = get_settings()
    # Local development is intentionally convenient, but production refuses to
    # start without a configured bearer token (see main.py startup validation).
    if settings.app_env == "development" and not settings.loopr_api_token:
        return "local-developer"
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Bearer token required")
    supplied = authorization.removeprefix("Bearer ").strip()
    if not secrets.compare_digest(supplied, settings.loopr_api_token):
        raise HTTPException(status_code=401, detail="Invalid API token")
    return "authenticated-user"
