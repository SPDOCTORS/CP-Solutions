from collections import deque
t=int(input())
for _ in range(t):
    n=int(input())
    p=list(map(int,input().split()))
    d=deque()
    for x in p:
        if not d:
            d.append(x)
        elif x<d[0]:
            d.appendleft(x)
        else:
            d.append(x)
    print(*d)
    