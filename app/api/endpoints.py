from fastapi import APIRouter, HTTPException

from app.schemas import Answer, GetMessage

router = APIRouter(prefix="/api")


@router.post("/encrypt", response_model=Answer)
def encryption(message: GetMessage):
    # doing something
    try:
        result = message.text
        return Answer(result=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
