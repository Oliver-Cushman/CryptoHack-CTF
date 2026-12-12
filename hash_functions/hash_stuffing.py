import json
import socket

from source import cryptohash

m1 = b"A"
m2 = m1 + bytes([31]) * 31
assert m1 != m2 and cryptohash(m1) == cryptohash(m2)

request = json.dumps({"m1": m1.hex(), "m2": m2.hex()}) + "\n"
with socket.create_connection(("socket.cryptohack.org", 13405), timeout=10) as sock:
        sock.sendall(request.encode())
        sock.shutdown(socket.SHUT_WR)
        while response := sock.recv(4096):
            print(response.decode(), end="")
