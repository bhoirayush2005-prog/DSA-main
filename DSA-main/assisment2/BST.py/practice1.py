# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.left = None
#         self.right = None

# root = Node(5)
# root.left = (4)
# root.right = (15)
# root.left.right = ()

class Node:
    def __init__ (self,value):
        self.right=None
        self.left = None
        self.data = value

    def insert(root,value):
        