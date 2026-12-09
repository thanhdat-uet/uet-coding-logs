d = tuple(map(int, input().split()))
k=int(input())
n=len(d)
k= k % n
result=t[k:] + t[:k]
print(result)
