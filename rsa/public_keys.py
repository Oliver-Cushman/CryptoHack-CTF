def get_public_key(p, q, e=65537):
    return (p * q, e)

def rsa_encrypt(message, key):
    return pow(message, key[1], key[0])

message = 12
p = 17
q = 23
key = get_public_key(p, q)
print(rsa_encrypt(message, key))