T = int(input())

for _ in range(T):
    N, C = map(int, input().split())

    result = N // C
    if N % C:
        result += 1

    print(result)