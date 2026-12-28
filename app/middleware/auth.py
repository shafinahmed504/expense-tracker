import os
from collections.abc import Callable
import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

bearer = HTTPBearer()
def auth(*roles:str):
    def check_role(request:Request,credentials:HTTPAuthorizationCredentials=Depends(bearer)):
        try:
            decoded=jwt.decode(
                credentials.credentials,
                os.environ["SECRET_KEY"],
                algorithms=["HS256"]
            )
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401,detail="invalid or expired token")
        request.state.user=decoded

        if roles and decoded.get("role") not in roles:
            raise HTTPException(status_code=403,detail="unauthorized")

        return decoded
    return check_role




        