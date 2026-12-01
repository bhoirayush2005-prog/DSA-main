
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert a score
    def insert(self, root, value):
        if root is None:
            return Node(value)

        if value < root.data:
            root.left = self.insert(root.left, value)

        elif value > root.data:
            root.right = self.insert(root.right, value)

        return root

    # 2. Display scores in ascending order
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. Find lowest score
    def lowest(self):
        if self.root is None:
            print("Tree is empty")
            return

        temp = self.root

        while temp.left is not None:
            temp = temp.left

        print("Lowest Score:", temp.data)

    # 3. Find highest score
    def highest(self):
        if self.root is None:
            print("Tree is empty")
            return

        temp = self.root

        while temp.right is not None:
            temp = temp.right

        print("Highest Score:", temp.data)

    # 4. Count scores above 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count +
                self.count_above_50(root.left) +
                self.count_above_50(root.right))

    # 5. Search a score
    def search(self, root, value):
        if root is None:
            return False

        if root.data == value:
            return True

        if value < root.data:
            return self.search(root.left, value)

        else:
            return self.search(root.right, value)

    # Find minimum node in a subtree
    def find_min(self, root):
        while root.left is not None:
            root = root.left

        return root

    # 6. Delete a node
    def delete(self, root, value):
        if root is None:
            return None

        if value < root.data:
            root.left = self.delete(root.left, value)

        elif value > root.data:
            root.right = self.delete(root.right, value)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # 7. Find average
    def calculate_average(self, root):
        if root is None:
            return (0, 0)

        left_sum, left_count = self.calculate_average(root.left)
        right_sum, right_count = self.calculate_average(root.right)

        total = root.data + left_sum + right_sum
        count = 1 + left_count + right_count

        return (total, count)


# Main program
tree = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

# Insert all scores
for score in scores:
    tree.root = tree.insert(tree.root, score)

# Display ascending order
print("Scores in Ascending Order:")
tree.inorder(tree.root)

# Highest and lowest
print("\n")
tree.highest()
tree.lowest()

# Count above 50
print("Students scoring above 50:",
      tree.count_above_50(tree.root))

# Search
value = 67

if tree.search(tree.root, value):
    print(value, "Found")
else:
    print(value, "Not Found")

# Delete node 67
tree.root = tree.delete(tree.root, 67)

print("After deleting 67:")
tree.inorder(tree.root)

# Average
total, count = tree.calculate_average(tree.root)

if count > 0:
    print("\nAverage Score:", total / count)
else:
    print("\nTree is empty")
