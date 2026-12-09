t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    a.sort()

    total = 0
    ans = float('-inf')

    for x in a:
        current = x - total
        ans = max(ans, current)
        total += current

    print(ans)