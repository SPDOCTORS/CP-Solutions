import math
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    minimum=min(a)
    ans=0
    for x in a:
        ans=math.gcd(ans,x-minimum)
    if ans==0:
        print(-1)
    else:
        print(ans)
    