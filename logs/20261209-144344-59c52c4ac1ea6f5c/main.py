d1 = eval(input())
d2 = eval(input())
for k in d2:
  d1[k] = d1.get(k, 0) + d2[k]
print(dict(sorted(d1.items())))  