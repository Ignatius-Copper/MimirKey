# RSA
import random


def generator_d(e, N):
    modulus = N
    x0, x1 = 0, 1
    if N == 1:
        return 0
    while e > 1:
        q = e // N
        e, N = N, e % N
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += modulus
    return x1


def check_on_common_numbers(q):
    check_number = False
    num = 2
    if q <= 1:
        return False
    while check_number != True:
        if q % num == 0:
            return False
        elif num * num > q:
            return True
        else:
            num += 1


def RSA_generator_keys():
    equals = True
    while equals == True:
        p = random.randint(100000, 1000000)
        q = random.randint(100000, 1000000)
        if p != q and check_on_common_numbers(p) and check_on_common_numbers(q):
            equals = False
            n = p * q
            break
    e = 65537
    phi = (p - 1) * (q - 1)
    return e, n, phi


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


# ElGamal
def is_primary_root(p, factors):
    while True:
        is_good = True
        g = random.randint(2, p - 1)
        for i in factors:
            if pow(g, (p - 1) // i, p) == 1:
                is_good = False
                break
        if is_good == True:
            return g


def simple_multipliers(p):
    n = p - 1
    d = 2
    factors = set()
    while d * d <= n:
        if n % d == 0:
            factors.add(d)
            while n % d == 0:
                n = n // d
        d += 1
    if n > 1:
        factors.add(n)
    return factors


def generator_key():
    while True:
        p = random.randint(10000, 10000000)
        if check_on_common_numbers(p):
            break
    x = random.randint(2, p - 2)
    g = is_primary_root(p, simple_multipliers(p))
    y = pow(g, x, p)
    return y, g, p, x


def elgamal_encode(text, y, g, p):
    string_cipher = ""
    for i in text:
        if ord(i) < p:
            k = random.randint(1, p - 1)
            a = pow(g, k, p)
            b = (ord(i) * pow(y, k, p)) % p
            string_cipher += str(a) + "_" + str(b) + ","
        else:
            raise ValueError("Symbol is too huge")
    return string_cipher.rstrip(",")


def elgamal_decode(cipher_text: str, x, p):
    if not cipher_text:
        raise ValueError("List is empty")
    decode_string = ""
    text_list = cipher_text.split(",")
    for i in text_list:
        a, b = i.split("_")
        m = (int(b) * pow(int(a), -x, p)) % p
        decode_string += chr(m)
    return decode_string
