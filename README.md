# MimirKey
* This project was created for educational purposes; it is intended for exploring how encryption works under the hood and how it can be integrated into server-side or client-side processing.
# About a Project
* This project was created to demonstrate how a client-server architecture functions. 
* It includes custom implementations—built without any external libraries—of symmetric encryption algorithms (DES, TEA, and GOST Magma) as well as asymmetric encryption algorithms (RSA and ElGamal).
# How run
```text
uvicorn main:app --reload
```
# Performance and Security

Key generation for the ElGamal algorithm takes, on average, **3–6 seconds**. This is the result of two deliberate design choices:

1. **Use of Safe Primes:** To protect against discrete logarithm attacks and to facilitate the efficient discovery of a primitive root $g$, the modulus $p$ is generated using the formula $p = 2q + 1$. Both $q$ and $p$ are subjected to 40 rounds of the Miller-Rabin primality test. Finding such a pair requires, on average, 150–200 times more checks than finding a standard prime number.
2. **Pure Python (Zero-Dependencies):** The implementation relies exclusively on the Python standard library (specifically the `secrets` module) and avoids external C-based extensions (such as `gmpy2` or `cryptography`). This ensures the underlying cryptographic mathematics remain transparent and easy to follow.

> **Tip:** Key generation is performed only once during initialization; the actual encryption and decryption of messages occur instantaneously (< 0.01 seconds).

# How does this work
1. First, the client interacts with a form and can select an encryption option.
2. The client enters the key they wish to use to encrypt the information. For RSA and ElGamal, both a public key and a private key are required; however, only the public key is needed for encryption, while only the private key is needed for decryption.
3. Enter text for encryption.
4. Then, the user clicks the "Encrypt" button, and the data to be encrypted—packaged in JSON format—is sent to the server via a POST request.
5. The server processes the information it receives and sends an encrypted message back to the client.
# Project Architecture
```text
FastApi_project/
├── app/
│   ├── api/
│   │   ├── endpoints.py   # Routes for the API (/api/encrypt) and the page (/)
│   │   └── web.py         # A separate router for HTML pages
│   ├── services/
│   │   ├── asymmetric.py  # this our assymetric encryption function
|   |   ├── crypto.py      # An intermediary layer is needed to ensure correct data passing
|   |   └── symmetric.py   # this our symmetric encryption function
|   ├── repository/        # if in the future we decide to add a database
|   ├── static/
|   |   ├── home_page.css  # style for HTML
|   |   └── home_page.js   #needed for packaging messages into JSON and for user selection
│   ├── templates/
│   │   └── index.html     # Interface HTML code
│   ├── __init__.py
│   └── schemas.py         # Request and response Pydantic models
└── main.py                # Entry point, router connection
```
# Disclaimer
**This project is for educational purposes only; do not use it to encrypt real data.**
1. Because DES encryption has been cracked and can be broken via brute force.
2. In encryption, TEA has a number of vulnerabilities:
   * Equivalent-key attacks
   * Related-key attacks
   *  Small block size.
3. My variation of RSA cannot be used due to the small key size; furthermore, RSA is not used to encrypt data directly, but rather to encrypt the keys for other, faster encryption methods.
4. My variation of ElGamal cannot be used because it relies on the `random` library; since the numbers it generates can be predicted, you should use the `secrets` library instead.
5. My version of GOST cannot be used due to the short key length; a key of 1024 bits or longer must be used.

