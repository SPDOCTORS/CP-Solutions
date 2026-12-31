# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap=[]
        for i,head in enumerate(lists):
            if head is not None:
                heapq.heappush(heap,(head.val,i,head))
        dummy=ListNode(0)
        curr=dummy
        while heap:
            val,i,node=heapq.heappop(heap)
            curr.next=node
            curr=curr.next
            if node.next is not None:
                heapq.heappush(heap,(node.next.val,i,node.next))
        return dummy.next
        