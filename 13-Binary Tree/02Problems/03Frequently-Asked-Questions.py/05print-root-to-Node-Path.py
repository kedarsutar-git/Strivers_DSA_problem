'''
Given the root of a binary tree, return all root-to-leaf paths in any order. List each path from the root to its leaf.

A leaf has neither a left child nor a right child.

Example 1:
Input : root = [1, 2, 3, null, 5, null, 4]

Output : [ [1, 2, 5] , [1, 3, 4] ]

Explanation : There are only two paths from root to leaf.

From root 1 to 5 , 1 -> 2 -> 5.

From root 1 to 4 , 1 -> 3 -> 4.



Example 2:
Input : root = [1, 2, 3, 4, 5]

Output : [ [1, 2, 4] , [1, 2, 5] , [1, 3] ]

'''

class Node(object):
    def __init__(self, val, left=None, right=None):
        self.data = val
        self.left = left
        self.right = right

class Solution:
    def dfs(self, node, current_path, paths):
        if node is None:
            return

        current_path.append(node.data)

        if node.left is None and node.right is None:
            paths.append(current_path.copy())
        else:
            self.dfs(node.left, current_path, paths)
            self.dfs(node.right, current_path, paths)

        current_path.pop()

    def allRootToLeaf(self, root):
        paths = []
        self.dfs(root, [], paths)
        return paths



root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

obj = Solution()
print(obj.allRootToLeaf(root))

