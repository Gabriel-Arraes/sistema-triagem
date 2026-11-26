class Node: 
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

        

class BinaryTree:
    def __init__(self):
        self.root = None
        
    def insert(self, data):
        newNode = Node(data)
        
        if (self.isEmpty()):
            self.root = newNode
            return
        
        self.insertRecursive(self.root, newNode)
    
    def insertRecursive(self, currentNode, newNode):
        if newNode.data < currentNode.data:
            if currentNode.left is None:
                currentNode.left = newNode
            else:
                self.insertRecursive(currentNode.left, newNode)
        
        else:
            if currentNode.right is None:
                currentNode.right = newNode
            else:
                self.insertRecursive(currentNode.right, newNode)
            
    
    def isEmpty(self):
        return self.root == None
        

tree = BinaryTree()
tree.insert(1)
tree.insert(3)

print(tree.root.data)
print(tree.root.right.data)

