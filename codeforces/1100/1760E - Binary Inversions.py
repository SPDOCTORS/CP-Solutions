def countInversions(arr):
    ones=0
    inv=0
    for num in arr:
        if num==1:
            ones+=1
        else:
            inv+=ones
    return inv
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    ans=countInversions(arr)
    for i in range(n):
        if arr[i]==0:
            arr[i]=1
            ans=max(ans,countInversions(arr))
            arr[i]=0
            break
    for i in range(n-1,-1,-1):
        if arr[i]==1:
            arr[i]=0
            ans=max(ans,countInversions(arr))
            arr[i]=1
            break
    print(ans)
            