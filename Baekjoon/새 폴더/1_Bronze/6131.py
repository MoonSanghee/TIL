n = int(input())
result = 0

for i in range(1, 501):
    a = (i ** 2 + n) ** 0.5
    if a % 1 == 0:
        result += 1

print(result)