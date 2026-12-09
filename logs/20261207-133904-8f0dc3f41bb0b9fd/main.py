hip = list(map(int, input().split()))
result=[]
for x in hip:
    if x not in result:
        result.append(x)
print(result)
           