from fastapi import FastAPI, HTTPException
from jose import jwt
from datetime import datetime, timedelta

app = FastAPI()

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

@app.post("/login")
def login(username: str, password: str):
    if username != "admin" or password != "1234":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    payload = {
        "sub": username,
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token}

