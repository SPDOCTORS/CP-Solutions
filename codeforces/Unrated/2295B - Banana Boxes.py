t=int(input())
for _ in range(t):
    n=int(input())
    p=list(map(int,input().split()))
    d={}
    for i in range(n):
        d[p[i]]=i+1
    current=1
    total=0
    for i in range(n,0,-1):
        total+=abs(current-d[i])
        current=d[i]
    print(total)