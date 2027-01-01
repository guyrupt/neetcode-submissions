# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    
    def reorderList(self, head: Optional[ListNode]) -> None:
        def reverseList(node):
            prev = None
            while node:
                temp = node.next
                node.next = prev
                prev = node
                node = temp
            return prev
        
        slow, fast = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        temp = slow.next 
        slow.next = None
        temp = reverseList(temp)

        curr = head
        
        while temp:
            t1 = curr.next
            t2 = temp.next

            curr.next = temp
            temp.next = t1

            temp = t2
            curr = t1
            
            

