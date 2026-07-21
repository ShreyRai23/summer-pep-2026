class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
        
root = TreeNode(10)   
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(3)
root.left.right = TreeNode(7)
root.right.left = TreeNode(12)
root.right.right = TreeNode(17)


print("Root Node:", root.data)
print("Left Child:", root.left.data)
print("Right Child:", root.right.data)


def print_in_order(node):
    if node is None:
        return
    print_in_order(node.left)
    print(node.data, end=" ")
    print_in_order(node.right)
   
    
def print_pre_order(node):
    if node is None:
        return
    print(node.data, end=" ")
    print_pre_order(node.left)
    print_pre_order(node.right)
    
def print_post_order(node):
    if node is None:
        return
    print_post_order(node.left)
    print_post_order(node.right)
    print(node.data, end=" ")

    
print("In-order Traversal:")
print_in_order(root)  
print("\n")   

print("Pre-order Traversal:")
print_pre_order(root)
print("\n") 

print("Post-order Traversal:")
print_post_order(root)
print("\n") 
            