def hamming_distance():
  return bin(x ^  y).count('1')
x, y=map(int, int().input())
print(hamming_distance(x,y))
