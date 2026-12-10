class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n=len(s) 
        m=len(sub)
        allowed=set()
        for old,new in mappings:
            allowed.add((old,new))
        for i in range(n-m+1):
            flag=True
            for j in range(m):
                if sub[j] != s[i+j] and (sub[j], s[i+j]) not in allowed:
                    flag = False
                    break
            if flag:
                return True
        return False
        