thanhdat=input().split()
result={}
for i in range(0, len(thanhdat), 2):
   result[thanhdat[i + 1]] = thanhdat[i]
print(result)  