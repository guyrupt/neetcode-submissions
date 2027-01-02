# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        carry = 0
        while l1 and l2:
            temp = (l1.val + l2.val + carry)
            carry = temp // 10
            left = temp % 10
            node = ListNode(left)
            curr.next = node
            curr = curr.next
            l1 = l1.next
            l2 = l2.next

        l3 = l1 or l2
        while l3:
            temp = carry + l3.val
            carry = temp // 10
            left = temp % 10
            node = ListNode(left)
            curr.next = node
            curr = curr.next
            l3 = l3.next

        if carry:
            node = ListNode(carry)
            curr.next = node
            curr = curr.next

        return dummy.next
