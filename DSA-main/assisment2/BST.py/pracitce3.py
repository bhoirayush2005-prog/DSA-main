from collections import deque


class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. INSERTION (handles empty tree, duplicates, and normal insertion)
    def insert(self, new_node):
        if not isinstance(new_node, Node):
            new_node = Node(new_node)

        # Situation A: Empty tree
        if self.root is None:
            self.root = new_node
            return

        