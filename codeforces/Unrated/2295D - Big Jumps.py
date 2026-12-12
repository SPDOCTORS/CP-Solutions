t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    ans=0
    count=1
    previous=s[0]
    for i in range(1,n):
        current=s[i]
        if (previous in "LR" and current in "LR") or (previous in "UD" and current in "UD"):
            if previous!=current:
                ans+=count
            count+=1
        else:
            count=1
        previous=current
    print(ans)
        
            