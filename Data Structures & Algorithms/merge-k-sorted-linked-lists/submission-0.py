# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        heap = [[head.val, i, head] for i, head in enumerate(lists) if head]
        heapq.heapify(heap)

        while heap:
            _, i, next_node = heapq.heappop(heap)
            curr.next = next_node
            next_node = next_node.next
            if next_node:
                heapq.heappush(heap, [next_node.val, i, next_node])
            curr = curr.next
        
        return dummy.next


            

