d = tuple(map(int, input().split()))
k=int(input())
n=len(t)
n= k % n
result=t[k:] + t[:k]
print(result)
