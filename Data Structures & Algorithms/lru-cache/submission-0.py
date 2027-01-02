class Node:
        def __init__(self, k = 0, v = 0):
            self.val, self.key = v, k
            self.left, self.right = None, None
class LRUCache:

    
    
    def __init__(self, capacity: int):
        self.left_dum, self.right_dum = Node(), Node()
        self.left_dum.right = self.right_dum
        self.right_dum.left = self.left_dum
        self.key_node = {}
        self.cap = capacity

    def del_node(self, node):
        left_node, right_node = node.left, node.right
        left_node.right = right_node
        right_node.left = left_node
        node.left, node.right = None, None

    def move_front(self, node):
        origin_front = self.right_dum.left
        origin_front.right = node
        node.left, node.right = origin_front, self.right_dum
        self.right_dum.left = node 

    def get(self, key: int) -> int:
        if key in self.key_node:
            self.del_node(self.key_node[key])
            self.move_front(self.key_node[key])
            return self.key_node[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.key_node:
            self.del_node(self.key_node[key])
            self.move_front(self.key_node[key])
            self.key_node[key].val = value
            return 
        if len(self.key_node) == self.cap:
            node_2_del = self.left_dum.right
            self.del_node(node_2_del)
            del self.key_node[node_2_del.key]
        self.key_node[key] = Node(key, value)
        self.move_front(self.key_node[key])

        
