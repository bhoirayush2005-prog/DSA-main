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

        temp = self.root
        while True:
            # Situation B: Duplicate value (standard BST ignores duplicates)
            if new_node.data == temp.data:
                print(f"Duplicate {new_node.data} ignored.")
                return
            elif new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # 2. SEARCHING (returns Node if found, None if not found / empty tree)
    def search(self, key):
        temp = self.root
        while temp is not None:
            if key == temp.data:
                return temp
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return None

    # 3. FIND MIN & MAX (handles empty tree and non-empty tree)
    def find_min_node(self, node):
        if node is None:
            return None
        while node.left is not None:
            node = node.left
        return node

    def find_max_node(self, node):
        if node is None:
            return None
        while node.right is not None:
            node = node.right
        return node

    # 4. DELETION (handles empty tree, missing key, root deletion, and 3 node cases)
    def delete(self, key):
        self.root = self._delete_rec(self.root, key)

    def _delete_rec(self, node, key):
        # Situation A: Empty tree or key not found
        if node is None:
            print(f"Value {key} not found in BST.")
            return None

        if key < node.data:
            node.left = self._delete_rec(node.left, key)
        elif key > node.data:
            node.right = self._delete_rec(node.right, key)
        else:
            # Key found — handle the 3 deletion cases:

            # Case 1: Leaf node (0 children)
            if node.left is None and node.right is None:
                return None

            # Case 2: Node with 1 child (only right or only left)
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: Node with 2 children
            # Replace with inorder successor (smallest value in right subtree)
            successor = self.find_min_node(node.right)
            node.data = successor.data
            node.right = self._delete_rec(node.right, successor.data)

        return node

    # 5. TRAVERSALS (DFS + BFS/Level-order)
    def inorder(self, temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)

    def preorder(self, temp):
        if temp is not None:
            print(temp.data, end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)

    def postorder(self, temp):
        if temp is not None:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data, end=" ")

    def level_order(self):
        if self.root is None:
            print("Tree is empty.")
            return
        queue = deque([self.root])
        while queue:
            curr = queue.popleft()
            print(curr.data, end=" ")
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)

    # 6. HEIGHT & NODE COUNTS
    def height(self, node):
        # Returns height in terms of edges (-1 for empty, 0 for single node)
        if node is None:
            return -1
        return 1 + max(self.height(node.left), self.height(node.right))

    def count_nodes(self, node):
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    # 7. VALIDATE BST (ensures entire subtrees respect min/max bounds)
    def is_valid_bst(self, node, min_val=float("-inf"), max_val=float("inf")):
        if node is None:
            return True
        if not (min_val < node.data < max_val):
            return False
        return (
            self.is_valid_bst(node.left, min_val, node.data)
            and self.is_valid_bst(node.right, node.data, max_val)
        )

    # 8. LOWEST COMMON ANCESTOR (LCA)
    def lca(self, n1, n2):
        temp = self.root
        while temp is not None:
            if n1 < temp.data and n2 < temp.data:
                temp = temp.left
            elif n1 > temp.data and n2 > temp.data:
                temp = temp.right
            else:
                return temp
        return None

    