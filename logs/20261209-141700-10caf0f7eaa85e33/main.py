thanhdat=list(map(int, input().split()))
result={'positives:': 0, 'negatives':0, 'zeros':0}
for i in thanhdat:
    if i > 0:
      result['positives']+=1
    elif i < 0:
      result['negatives']+=1
    else:
      result['zeros']+=1
print(result)      
      