t = tuple(map(int, input().split()))
k=int(input())
n=len(t)
k= k % n
result=t[k:] + t[:k]
print(result)
