t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    ans=0
    for k in range(1,n+1):
        if n%k==0:
            weights=[]
            for i in range(0,n,k):
                weight=sum(a[i:i+k])
                weights.append(weight)
            ans=max(ans,max(weights)-min(weights))
    print(ans)