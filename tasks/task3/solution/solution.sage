#!/usr/bin/env python3

from Crypto.Util.number import long_to_bytes

from pwn import *
context.encoding = 'utf8'


io = remote('3.120.130.198', int(2001))

io.recvuntil('n = ')
n = int(io.recvlineS(), 10)
io.recvuntil('e = ')
e = int(io.recvlineS(), 10)
io.recvuntil('flag_enc = ')
flag_enc = int(io.recvlineS(), 10)

print(f'{n = }')
print(f'{e = }')
print(f'{flag_enc = }')


def decrypt_c(c):
    assert c != flag_enc
    io.recvuntil('c: ')
    io.sendline(str(c))
    io.recvuntil('m = ')
    m = int(io.recvlineS(), 10)
    return m

flag_enc_square = pow(flag_enc, 2, n)
flag_dec_square = decrypt_c(flag_enc_square)
print(long_to_bytes(int(pow(flag_dec_square, 1/2))))
