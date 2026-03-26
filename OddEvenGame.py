n = int(input())
arr = list(map(int, input().split()))

even = []
odd = []

# Separate even and odd
for num in arr:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

result = even + odd
print(*result)


