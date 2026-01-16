from datetime import datetime, timedelta
from jose import jwt
from fastapi import Header, HTTPException

SECRET_KEY = "secretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# def auth(authorization: str = Header(...)):
#     try:
#         scheme, token = authorization.split(" ")
#         if scheme.lower() != "bearer":
#             raise HTTPException(status_code=401, detail="Invalid auth scheme")
#         return token
#     except:
#         raise HTTPException(status_code=401, detail="Authorization missing")