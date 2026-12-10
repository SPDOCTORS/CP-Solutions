import math
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    g_even=0
    g_odd=0
    for i in range(n):
        if i%2==0:
            g_even=math.gcd(g_even,a[i])
        else:
            g_odd=math.gcd(g_odd,a[i])
    valid_even=True
    for i in range(1,n,2):
        if a[i]%g_even==0:
            valid_even=False
            break
    if valid_even:
        print(g_even)
        continue
    valid_odd=True
    for i in range(0,n,2):
        if a[i]%g_odd==0:
            valid_odd=False
            break
    if valid_odd:
        print(g_odd)
    else:
        print(0)