n = 0
prob = 0

while prob < 0.75:
    n += 1
    product = 1
    for k in range(n):
        product *= (1 - k / 2048)
    prob = 1 - product

print(f"n = {n} with probability {prob}")