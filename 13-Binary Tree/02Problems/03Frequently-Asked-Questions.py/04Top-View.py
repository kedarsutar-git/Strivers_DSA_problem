'''
Given the root of a binary tree, return the top view of the binary tree.

The top view of a binary tree consists of the set of nodes visible when the tree is observed from above.

Return the values of these nodes ordered from the leftmost to the rightmost position.

If multiple nodes share the same horizontal distance from the root, only the node that appears first when traversing from left to right (i.e., the leftmost node) should be included in the result.

Example 1:
Input : root = [1, 2, 3, 4, 5, 6, 7]

Output : [4, 2, 1, 3, 7]

Explanation :



Example 2:
Input : root = [10, 20, 30, 40, 60, 90, 100]

Output : [40, 20, 10, 30, 100]

Explanation :


'''


'''
start from top left part to root ans stroe the number in array
then start from root.right to the top right node and store the number in the array

final return the stored array

'''

# Not for all problem 
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class Solution:
    def TopView(self, root):
        if root is None:
            return []

        boundary = []

        self.add_left_boundary(root, boundary)

        boundary.append(root.data)

        self.add_right_boundary(root, boundary)

        return boundary

    def add_left_boundary(self, root, boundary):
        current = root.left
        left_boundary = []

        while current is not None:
            left_boundary.append(current.data)

            if current.left is not None:
                current = current.left
            else:
                current = current.right

        boundary.extend(reversed(left_boundary))

    def add_right_boundary(self, root, boundary):
        current = root.right

        while current is not None:
            boundary.append(current.data)

            if current.right is not None:
                current = current.right
            else:
                current = current.left


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

obj = Solution()
print(obj.TopView(root))




# Optimal Valid for all problem

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

from collections import deque
class Solution:
    def topView(self, root):
        ans = []

        if root is None:
            return ans

        mpp = {}
        q = deque()
        q.append((root, 0))

        while q:
            node, line = q.popleft()

            if line not in mpp:
                mpp[line] = node.data

            if node.left is not None:
                q.append((node.left, line - 1))

            if node.right is not None:
                q.append((node.right, line + 1))

        for line in sorted(mpp):
            ans.append(mpp[line])

        return ans



root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

obj = Solution()
print(obj.topView(root))