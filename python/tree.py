from collections import deque

class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
        
idex = -1
def buildTree(preorder):
    global idex
    idex+=1
    if(preorder[idex] == -1):
        return None
    
    root = Node(preorder[idex])
    root.left = buildTree(preorder)
    root.right = buildTree(preorder)
    return root

def printTree(root):
    if root!=None:
        print(root.data)
        print()
        printTree(root.left)
        printTree(root.right)
        
def levelorderTraversal(root):
    if root is None:
        return
    q = deque()
    q.append(root)
    q.append(None)
    
    while(len(q)>0):
        curr = q.popleft()
        
        if curr is None:
            if len(q)>0:
                print()
                q.append(None)
                continue
            else:
                break
        print(curr.data,end=" ")
        if curr.left is not None:
            q.append(curr.left)
        if curr.right is not None:
            q.append(curr.right)
    print()
    
if __name__ == "__main__":
    preorder = [1, 2, -1, -1, 3, 4, -1, -1, 5, -1, -1]
    root = buildTree(preorder)
    levelorderTraversal(root)
        
     
              