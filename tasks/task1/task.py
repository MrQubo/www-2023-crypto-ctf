#!/usr/bin/env python3

from Crypto.Util.number import getPrime, bytes_to_long


from secret import FLAG


assert FLAG.startswith('CRY{')
assert FLAG.endswith('}')
assert len(FLAG) <= 42

m = bytes_to_long(FLAG.encode())

while True:
    p = getPrime(512)
    q = getPrime(512)
    n = p*q
    e = 65535
    phi = (p-1)*(q-1)
    try:
        d = pow(e, -1, phi)
    except ValueError:
        continue
    else:
        break

c = pow(m, e, n)
assert pow(c, d, n) == m
print(f'{c = }')
