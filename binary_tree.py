from patient import Patient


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
        if newNode.data.cpf < currentNode.data.cpf:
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

    def search(self,cpf):
        return self.searchRecursive(self.root, cpf )

    def searchRecursive(self, currentNode, cpf):
        if currentNode is None:
            return None
        
        elif cpf == currentNode.data.cpf:
            return currentNode.data
                
        elif cpf < currentNode.data.cpf:
            return self.searchRecursive(currentNode.left, cpf)
        
        else:
            return self.searchRecursive(currentNode.right, cpf)
    
    def findMin(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current.data
    
    def remove(self, cpf):
        self.root = self.removeRecursive(self.root, cpf)
    
    def removeRecursive(self, currentNode, cpf):
        if currentNode is None:
            return currentNode
        
        if cpf < currentNode.data.cpf:
            currentNode.left = self.removeRecursive(currentNode.left, cpf)
        
        elif cpf > currentNode.data.cpf:
            currentNode.right = self.removeRecursive(currentNode.right, cpf)
        
        else:
            if currentNode.left is None:
                return currentNode.right
            
            elif currentNode.right is None:
                return currentNode.left
            
            minValue = self.findMin(currentNode.right)
            currentNode.data = minValue
            currentNode.right = self.removeRecursive(currentNode.right, minValue.cpf)
        
        return currentNode
          
            

        
if __name__ == "__main__":
    tree = BinaryTree()
    p1 = Patient("222","Gabriel Arraes", 21, "94992376341")
    p2 = Patient("333", "Gustavo Cardoso", 21, "6398435873")
    p3 = Patient("111", "Gustavo Lima", 20, "63991539139")
    tree.insert(p1)
    tree.insert(p2)
    tree.insert(p3)
    print(tree.search("333").name)
    print(tree.search("111").name)
    print(tree.search("999"))

