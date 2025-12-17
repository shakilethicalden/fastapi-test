from fastapi import Header, HTTPException, status

EXPECTED_KEY = "test-key-123"

def require_api_key(x_api_key: str | None = Header(default=None)):
    if x_api_key is None:
        return True
    if x_api_key != EXPECTED_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return True

