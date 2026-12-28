class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen=set()
        for mask in range(16):
            cnt=mask.bit_count()
            if cnt>presses or (presses-cnt)%2!=0:
                continue
            state=[]
            for j in range(1,n+1):
                bulb=1
                if mask & 1:
                    bulb ^= 1

                if mask & 2 and j % 2 == 0:
                    bulb ^= 1

                if mask & 4 and j % 2 == 1:
                    bulb ^= 1

                if mask & 8 and j % 3 == 1:
                    bulb ^= 1

                state.append(bulb)

            seen.add(tuple(state))

        return len(seen)