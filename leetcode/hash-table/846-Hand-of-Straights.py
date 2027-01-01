from collections import Counter
import heapq
class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0:
            return False
        freq=Counter(hand)
        heap=[]
        for key in freq.keys():
            heapq.heappush(heap,key)
        while heap:
            first=heap[0]
            for card in range(first,first+groupSize):
                if freq[card]==0:
                    return False
                freq[card]-=1
                if freq[card]==0:
                    if card!=heap[0]:
                        return False
                    heapq.heappop(heap)
        return True
        
        