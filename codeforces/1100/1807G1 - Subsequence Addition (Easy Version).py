t=int(input())
for _ in range(t):
    n=int(input())
    c=list(map(int,input().split()))
    c.sort()
    if 1 not in c:
        print("NO")
        continue
    total=1
    flag=True
    for i in range(1,n):
        if c[i]<=total:
            total+=c[i]
        else:
            flag=False
            break
    if flag:
        print("YES")
    else:
        print("NO")