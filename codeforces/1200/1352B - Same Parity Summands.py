t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    odd_last=n-k+1
    even_last=n-2*(k-1)
    if odd_last>0 and odd_last%2==1:
        ans=[1]*(k-1)
        ans.append(odd_last)
        print("YES")
        print(*ans)
        
    elif even_last>0 and even_last%2==0:
        ans=[2]*(k-1)
        ans.append(even_last)
        print("YES")
        print(*ans)
        
    else:
        print("NO")
    
    
        
    