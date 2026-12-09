thanhdat = list(map(int, input().split()))
print(max(thanhdat, key=lambda x: (thanhdat.count(x), -x)))
