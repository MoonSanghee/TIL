result = 0
n = int(input())

for _ in range(n):
    left = input()
    left = int(left[2:])
    if left <= 90:
        result += 1

print(result)