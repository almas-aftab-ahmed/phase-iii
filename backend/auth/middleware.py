from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
import os

# Placeholder for Better Auth integration
# In a real application, this would integrate with Better Auth's SDK or API
# to validate tokens, user sessions, etc.

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Allow OPTIONS requests to pass through without authentication check
        if request.method == "OPTIONS":
            return await call_next(request)

        # Skip authentication for specific public endpoints if needed
        # For example, a login endpoint
        if request.url.path == "/api/login": # Example public endpoint
            return await call_next(request)

        # Implement your authentication logic here
        # Example: check for a token in headers
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Not authenticated"
            )

        # In a real scenario, validate the token with Better Auth
        # For now, we'll just check if a token is present
        token = auth_header.split(" ")[1]
        if not token: # Placeholder for actual token validation
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token"
            )

        # If authentication is successful, you might want to add user info to the request state
        # request.state.user_id = "some_user_id_from_token"

        response = await call_next(request)
        return response
