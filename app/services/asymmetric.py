# RSA
import random
import secrets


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


def is_prime(n, k=40):
    if n <= 1:
        return False
    elif n <= 3:
        return True
    elif n % 2 == 0:
        return False
    r = 0
    d = n - 1
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(k):
        a = secrets.SystemRandom().randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        else:
            for _ in range(r - 1):
                x = pow(x, 2, n)
                if x == n - 1:
                    break
            else:
                return False
    return True


def RSA_generator_keys():
    equals = True
    while equals == True:
        p = secrets.randbits(256) | (1 << 255) | 1
        q = secrets.randbits(256) | (1 << 255) | 1
        if p != q and is_prime(p) and is_prime(q):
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
        p = secrets.randbits(257)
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
