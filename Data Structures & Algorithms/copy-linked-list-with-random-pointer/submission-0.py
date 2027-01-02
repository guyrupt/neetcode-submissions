"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        id_obj = {}


        def getNode(origin): # get the new node from the old node
            if origin is None:
                return None
            if id(origin) in id_obj:
                return id_obj[id(origin)]
            
            
            id_obj[id(origin)] = Node(origin.val)
            id_obj[id(origin)].next = getNode(origin.next)
            id_obj[id(origin)].random = getNode(origin.random)
            return id_obj[id(origin)] 
        
        return getNode(head)

