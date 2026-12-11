t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=[]
    for x in a:
        if x%3!=2:
            b.append(x)
    if not b:
        print(-1)
    else:
        print(min(b))
        