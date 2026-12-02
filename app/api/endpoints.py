from fastapi import APIRouter, HTTPException

from app.schemas import Answer, GetMessage
from app.services.crypto import process_crypto

router = APIRouter(prefix="/api")


@router.post("/encrypt", response_model=Answer)
def encryption(message: GetMessage):
    try:
        result = process_crypto(message)
        return Answer(result=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
