def eulers_totient(p, q):
    return (p - 1) * (q - 1)

if __name__ == "__main__":
    p = 857504083339712752489993810777
    q = 1029224947942998075080348647219

    print(eulers_totient(p, q))
