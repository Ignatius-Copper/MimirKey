from fastapi import APIRouter, HTTPException

from app.schemas import AlgorithmType, Answer, GetMessage, KeyPairResponce
from app.services.asymmetric import (
    RSA_generator_keys,
    generator_d,
    generator_key,
)
from app.services.crypto import process_crypto

router = APIRouter(prefix="/api")


@router.post("/encrypt", response_model=Answer)
def encryption(message: GetMessage):
    try:
        result = process_crypto(message)
        return Answer(result=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/generate-keys", response_model=KeyPairResponce)
def get_keys(algorithm: AlgorithmType):
    match algorithm:
        case AlgorithmType.RSA:
            e, N = RSA_generator_keys()
            d = generator_d(e, N)
            return KeyPairResponce(n=str(N), d=str(d))
        case AlgorithmType.ELGAMAL:
            y, g, p, x = generator_key()
            return KeyPairResponce(y=str(y), g=str(g), p=str(p), x=str(x))
        case _:
            HTTPException(400, "Не те переменные внесены")
