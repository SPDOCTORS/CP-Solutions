t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    ans=0
    count=1
    for i in range(1,n+1):
        if s[i]==s[i-1]:
            count+=1
        else:
            if count>=2:
                ans+=1
            count=1
    if count>=2:
        ans+=1
    print(ans)
            