t = int(input())

for _ in range(t):
    stat = list(map(int, input().split()))

    for i in range(4):
        stat[i] += stat[i + 4]

    if stat[0] < 1:
        stat[0] = 1

    if stat[1] < 1:
        stat[1] = 1

    if stat[2] < 0:
        stat[2] = 0

    result = stat[0] + 5 * stat[1] + 2 * stat[2] + 2 *stat[3]

    print(result)