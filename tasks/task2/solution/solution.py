#!/usr/bin/env python3

from Crypto.Util.number import long_to_bytes

from pwn import *
context.encoding = 'utf8'


io = remote('3.120.130.198', 2000)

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

print(long_to_bytes(decrypt_c(flag_enc + n)))
