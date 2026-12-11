t=int(input())
for i in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    previous=0
    ans=[]
    possible=True
    for num in a:
        options=[(num,"-"),(num+x,"+"),(num*x,"*")]
        options.sort()
        found=False
        for value,op in options:
            if value>=previous:
                previous=value
                ans.append(op)
                found=True
                break
        if not found:
            possible=False
            break
    if possible:
        print("".join(ans))
    else:
        print(-1)