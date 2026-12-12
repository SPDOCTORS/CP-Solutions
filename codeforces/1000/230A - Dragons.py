s,n=map(int,input().split())
dragons=[]
for _ in range(n):
    x,y=map(int,input().split())
    dragons.append((x,y))
dragons.sort()
possible=True
for x,y in dragons:
    if s>x:
        s+=y
    else:
        possible=False
        break
if possible:
    print("YES")
else:
    print("NO")