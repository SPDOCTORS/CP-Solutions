t=int(input())
for _ in range (t):
    a,b,x,y,n=map(int,input().split())
    a1,b1,n1=a,b,n
    a2,b2,n2=a,b,n
    d=min(a1-x,n1)
    a1-=d
    n1-=d
    b1-=min(b1-y,n1)
    product1=a1*b1
    d=min(b2-y,n2)
    b2-=d
    n2-=d
    a2-=min(a2-x,n2)
    product2=a2*b2
    print(min(product1,product2))