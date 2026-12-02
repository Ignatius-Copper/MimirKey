from app.schemas import AlgorithmType, GetMessage
from app.services.symmetric import Des_decode, Des_encode, tea_decode, tea_encode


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
        case _:
            raise ValueError("Not add this algorithm yet")
