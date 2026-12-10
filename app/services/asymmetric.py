def RSA_encode(text, n):
    e = 65537
    n_int = int(n)
    text_bit = text.encode("utf-8")
    text_huge_integer = int.from_bytes(text_bit, "big")
    if n_int < text_huge_integer:
        raise ValueError("key too small for encoding ")
    result = pow(text_huge_integer, e, n_int)
    return str(result)


def RSA_decode(text, n, d):
    n_int = int(n)
    d_int = int(d)
    if int(text) >= n_int:
        raise ValueError("key too small for decoding ")
    text_int = pow(int(text), d_int, n_int)
    if text_int == 0:
        raise ValueError("You forget about write a cipher text")
    text_lenght = (text_int.bit_length() + 7) // 8
    text_byte = text_int.to_bytes(text_lenght, "big")
    return text_byte.decode("utf-8")
