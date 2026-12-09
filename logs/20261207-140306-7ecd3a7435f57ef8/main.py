def hamming_distance(x,y):
  return bin(x ^ y).count('1')
x,y=map(int,input().split())
print(hamming_distance(x,y))
