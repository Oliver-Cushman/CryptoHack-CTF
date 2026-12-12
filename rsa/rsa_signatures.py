from Crypto.Util.number import bytes_to_long
from Crypto.Hash import SHA256

def rsa_sign(message, n, d):
    digest = SHA256.new(message).digest()
    return pow(bytes_to_long(digest), d, n)

key = {}
with open("rsa/private.key") as key_file:
    for line in key_file:
        name, value = line.split("=", 1)
        key[name.strip()] = int(value.strip())

print(rsa_sign(b"crypto{Immut4ble_m3ssag1ng}", key["N"], key["d"]))

