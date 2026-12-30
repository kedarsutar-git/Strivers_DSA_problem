# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        temp1 = []
        temp2 = []
        
        def find_path(node:'TreeNode',target:'TreeNode',path:list) ->bool:
            if not node:
                return False

            path.append(node)

            if node ==target:
                return True

            if find_path(node.left,target,path) or find_path(node.right,target,path):
                return True

            path.pop()
            return False

        find_path(root,p,temp1)
        find_path(root,q,temp2)

        lca = None

        for node1,node2 in zip(temp1,temp2):
            if node1 == node2:
                lca = node1

            else:
                break

        return lca

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(6)
root.right.right = TreeNode(34)
root.right.left = TreeNode(2)

object =Solution()
p = 2
q = 6
print(object.lowestCommonAncestor(root,p,q))