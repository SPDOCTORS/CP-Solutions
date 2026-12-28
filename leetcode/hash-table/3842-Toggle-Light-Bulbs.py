class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        for bulb in bulbs:
            if bulb in ans:
                ans.remove(bulb)
            else:
                ans.append(bulb)
        return sorted(ans)
        