t=int(input())
for _ in range (t):
    x=input()
    a=[0]+list(map(int,x))
    n=len(a)
    pos=n
    for i in range(n-1,-1,-1):
        if a[i]>=5:
            a[i-1]+=1
            pos=i
    for i in range(pos,n):
        a[i]=0
    ans="".join(map(str,a))
    print(ans.lstrip("0"))