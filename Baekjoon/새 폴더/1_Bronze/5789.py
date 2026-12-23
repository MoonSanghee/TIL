n = int(input())

for _ in range(n):
    code = input()
    if code[len(code) // 2] != code[(len(code) // 2) - 1]:
        print("Do-it-Not")
    else:
        print("Do-it")