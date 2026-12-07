n = int(input())
word = input()
result = 0

for i in word:
    if i in 'aeiou':
        result += 1

print(result)