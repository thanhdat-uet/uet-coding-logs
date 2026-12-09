def read():
    d = {}
    for p in input().split():
        k, v = p.split(":")
        d[k] = int(v) 
    return d 
d1, d2 = read(), read()
for k in d2:
    d1[k] = d1.get(k, 0) + d2[k]
print(dict(sorted(d1.iteams())))  