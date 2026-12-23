import os
import secrets
from dotenv import load_dotenv
from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

load_dotenv()

API_KEY = os.environ["API_KEY"]
header_cle = APIKeyHeader(name="X-API-Key", auto_error=False)

def verifier_cle(cle: str = Security(header_cle)):
    if not cle or not secrets.compare_digest(cle, API_KEY):
        raise HTTPException(status_code=401, detail="Cle API invalide")
    return cle
