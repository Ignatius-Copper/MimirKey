from enum import Enum

from pydantic import BaseModel


class AlgorithmType(str, Enum):
    DES = "des"
    TEA = "tea"
    GOST = "gost"
    RSA = "rsa"
    ELGAMAL = "elgamal"


class GetMessage(BaseModel):
    text: str
    algorithm: AlgorithmType = AlgorithmType.TEA
    key: str | None = None
    public_key: str | None = None
    private_key: str | None = None
    encryption: bool


class Answer(BaseModel):
    result: str


class KeyPairResponce(BaseModel):
    y: str | None = None
    g: str | None = None
    p: str | None = None
    x: str | None = None
    n: str | None = None
    d: str | None = None
