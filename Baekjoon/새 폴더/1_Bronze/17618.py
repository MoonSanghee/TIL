result = 0

for i in range(1, int(input()) + 1):
    n = sum([int(c) for c in str(i)])
    if i % n == 0:
        result += 1
        
print(result)