t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total_sum = sum(a)
    ans = n
    divisors=[]
    for i in range(1,int(total_sum**0.5)+1):
        if total_sum%i==0:
            divisors.append(i)
            if i!=total_sum//i:
                divisors.append(total_sum//i)
    for target in divisors:
        if total_sum % target != 0:
            continue

        curr_sum = 0
        curr_len = 0
        max_len = 0
        valid = True

        for x in a:
            curr_sum += x
            curr_len += 1

            if curr_sum > target:
                valid = False
                break

            if curr_sum == target:
                max_len = max(max_len, curr_len)
                curr_sum = 0
                curr_len = 0

        if valid and curr_sum == 0:
            ans = min(ans, max_len)

    print(ans)