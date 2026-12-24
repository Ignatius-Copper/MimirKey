from app.schemas import AlgorithmType, GetMessage
from app.services.asymmetric import (
    RSA_decode,
    RSA_encode,
    elgamal_decode,
    elgamal_encode,
    generator_key,
)
from app.services.symmetric import (
    Des_decode,
    Des_encode,
    Gost_decode,
    Gost_encode,
    tea_decode,
    tea_encode,
)


def process_crypto(message: GetMessage) -> str:
    match message.algorithm:
        case AlgorithmType.DES:
            if not message.key:
                raise ValueError("Not find a key")
            if message.encryption == True:
                return Des_encode(message.text, message.key)
            return Des_decode(message.text, message.key)
        case AlgorithmType.TEA:
            if not message.key:
                raise ValueError("Not find a key")
            if message.encryption == True:
                return tea_encode(message.text, message.key)
            return tea_decode(message.text, message.key)
        case AlgorithmType.GOST:
            if not message.key:
                raise ValueError("Not fing a key")
            if message.encryption == True:
                return Gost_encode(message.text, message.key)
            return Gost_decode(message.text, message.key)
        case AlgorithmType.RSA:
            if not message:
                raise ValueError("not find a key")
            if message.encryption == True:
                return RSA_encode(message.text, message.public_key)
            return RSA_decode(message.text, message.public_key, message.private_key)
        case AlgorithmType.ELGAMAL:
            y, g, p, x = generator_key()
            if not message:
                raise ValueError("not find a key")
            if message.encryption == True:
                return elgamal_encode(message.text, y, g, p)
            return elgamal_decode(message.text, x, p)
        case _:
            raise ValueError("Not add this algorithm yet")
