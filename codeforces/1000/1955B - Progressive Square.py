t=int(input())
for _ in range (t):
    n,c,d=map(int,input().split())
    b=list(map(int,input().split()))
    expected=[]
    start=min(b)
    for i in range(n):
        for j in range(n):
            expected.append(start+i*c+j*d)
    b.sort()
    expected.sort()
    if b==expected:
        print("YES") 
    else:
        print("NO")