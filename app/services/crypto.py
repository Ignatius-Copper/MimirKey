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
            if not message.text:
                raise ValueError("Input text")
            if message.encryption == True:
                if not message.public_key:
                    raise ValueError("System dont find a public key")
                return RSA_encode(message.text, message.public_key)
            if not message.private_key:
                raise ValueError("System dont find a private key")
            return RSA_decode(message.text, message.public_key, message.private_key)
        case AlgorithmType.ELGAMAL:
            if not message.text:
                raise ValueError("Input text")
            if message.encryption == True:
                if not message.public_key:
                    raise ValueError("System dont find a public key")
                public_key = message.public_key.split(",")
                return elgamal_encode(
                    message.text,
                    int(public_key[0]),
                    int(public_key[1]),
                    int(public_key[2]),
                )
            if not message.private_key:
                raise ValueError("System dont find a private key")
            private_key = message.private_key.split(",")
            return elgamal_decode(
                message.text, int(private_key[0]), int(private_key[1])
            )
        case _:
            raise ValueError("Not add this algorithm yet")
