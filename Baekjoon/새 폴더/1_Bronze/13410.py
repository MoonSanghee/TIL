li = []
n, k = map(int, input().split())

for i in range(1, k + 1):
    number = str(i * n)
    li.append(int(number[::-1]))

print(max(li))