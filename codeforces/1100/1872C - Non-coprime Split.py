from math import isqrt
t=int(input())
for _ in range(t):
    l,r=map(int,input().split())
    if r<4:
        print(-1)
        continue
    s=max(l,4)
    if s%2!=0:
        s+=1
    if s<=r:
        print(2,s-2)
        continue
    found=False
    for d in range(2,isqrt(l)+1):
        if l%d==0:
            print(d,l-d)
            found=True
            break
    if not found:
        print(-1)
    