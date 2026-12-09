t=int(input())
for _ in range(t):
    n,c=input().split()
    n=int(n)
    s=input()
    s=s+s
    max_wait=0
    if c=='g':
        print(0)
        continue
    for i in range(2*n-1,-1,-1):
        if s[i]=='g':
            next_green=i
        if i<n and s[i]==c:
            dist=next_green-i
            max_wait=max(max_wait,dist)
    print(max_wait)