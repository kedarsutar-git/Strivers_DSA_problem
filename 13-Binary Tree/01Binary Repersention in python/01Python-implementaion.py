class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

# Creating Node

root = Node(1)

root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

root.right.left = Node(6)
root.right.right = Node(7)



print(root.data)             # 1
print(root.left.data)        # 2
print(root.right.data)       # 3
print(root.left.left.data)   # 4
print(root.left.right.data)  # 5


'''
          1
        /   \
       2     3
      / \   / \
     4   5 6   7

'''
