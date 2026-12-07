class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        C=numChildren+1
        A=numAdults
        time=0
        while True:
            child_initial=min(C,8)
            adult_initial=min(A,4)
            unused_children=8-child_initial
            unused_adult=4-adult_initial
            children_served=min(C,8+unused_adult)
            adult_served=min(A,4+unused_children)
            if children_served>=C:
                return time
            C-=children_served
            A-=adult_served
            time+=5
        return time
        