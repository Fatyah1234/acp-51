n = int(input())

if n == 0:
print(0)
else:
pos = 1
while n & 1 == 0:
n >>= 1
pos += 1
print(pos)
