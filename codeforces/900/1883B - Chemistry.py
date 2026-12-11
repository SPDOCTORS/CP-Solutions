from collections import Counter

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()

    freq = Counter(s)
    odd_count = 0

    for count in freq.values():
        if count % 2 != 0:
            odd_count += 1

    if odd_count <= k + 1:
        print("YES")
    else:
        print("NO")