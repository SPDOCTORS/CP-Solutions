t=int(input())
for _ in range (t):
    s=input()
    n=len(s)
    last_one=0
    first_zero=n-1
    for i in range(n):
        if s[i]=='1':
            last_one=i
    for i in range(n):
        if s[i]=='0':
            first_zero=i
            break
    ans=first_zero-last_one+1
    print(ans)