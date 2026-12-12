from private_keys import private_key

def rsa_decrypt(ciphertext, key):
    return pow(ciphertext, key[1], key[0])

c = 77578995801157823671636298847186723593814843845525223303932
print (rsa_decrypt(c, private_key))