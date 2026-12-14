t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    if k>n+1:
        print("NO")
        continue
    a=[1]
    for i in range(n):
        a.append(3*2**i)
    print("YES")
    print(len(a))
    print(*a)