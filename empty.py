


num = [1,2,3,4,5,6,72,21,22]
num.sort()
print("second largest number",num[-2])  # Output: 22


def fun(n):
    r = []
    c = 2
    d = 3
    while c<=n:
        r.append(c)
        c += d
        d += 2
    return ",".join(r)