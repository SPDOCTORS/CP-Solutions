t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()

    count = s[:k].count('W')
    ans = count

    for i in range(1, n-k+1):
        if s[i-1] == 'W':
            count -= 1

        if s[i+k-1] == 'W':
            count += 1

        ans = min(ans, count)

    print(ans)