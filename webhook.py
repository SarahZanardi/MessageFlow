import os, json
from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv

load_dotenv()
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "MEU_TOKEN_VERIFICACAO")

app = FastAPI()

@app.get("/webhook")
async def verify(mode: str = None, token: str = None, challenge: str = None):
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)
    raise HTTPException(status_code=403, detail="Verification failed.")

@app.post("/webhook")
async def receive_update(request: Request):
    payload = await request.json()
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return {"status": "ok"}
