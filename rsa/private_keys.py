from eulers_totient import eulers_totient


def mmi(p, q, e=65537):
    return pow(e, -1, eulers_totient(p, q))

p = 857504083339712752489993810777
q = 1029224947942998075080348647219

private_key = (p * q, mmi(p, q))
# print(private_key[1])