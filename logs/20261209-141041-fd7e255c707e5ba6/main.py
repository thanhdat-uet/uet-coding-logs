data = input().split()
result ={}
for dat in data:
    key, value=dat.split(":")
    if key not in result:
       result[key] = []
    result[key].append(value)
print(result)  