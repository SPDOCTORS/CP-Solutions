t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    total=0
    best=0
    ans=0
    for i in range(min(n,k)):
        total+=a[i]
        best=max(best,b[i])
        ans=max(ans,total+(k-i-1)*best)
    print(ans)
    