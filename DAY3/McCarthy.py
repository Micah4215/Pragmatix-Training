def mcCarthy(n):
    if n>100:
        return n-10
    return mcCarthy(mcCarthy(n+11))

print(mcCarthy(120))