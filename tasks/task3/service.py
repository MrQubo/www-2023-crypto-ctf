#!/usr/bin/env python3

from secret import FLAG

from Crypto.Util.number import getPrime, bytes_to_long


assert FLAG.startswith('CRY{')
assert FLAG.endswith('}')
assert len(FLAG) < 64

flag_dec = bytes_to_long(FLAG.encode())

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

flag_enc = pow(flag_dec, e, n)
assert pow(flag_enc, d, n) == flag_dec
print(f'{n = }')
print(f'{e = }')
print(f'{flag_enc = }')

while True:
    c = int(input('c: '), 0)
    c %= n
    if c == flag_enc:
        print('Nope!')
        break
    m = pow(c, d, n)
    print(f'{m = }')
