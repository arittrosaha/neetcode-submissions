class Node:

    def __init__(self, key: int, val: int):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

class TreeMap:
    
    def __init__(self):
        self.root = None
    
    def _dfs(self, root: 'Node', key: int) -> Optional[Node]:
        if root == None:
            return None
        
        if root.key == key:
            return root
        elif key < root.key:
            return self._dfs(root.left, key)
        else:
            return self._dfs(root.right, key)
    
    def _leftDfs(self, root: Optional[Node]) -> Optional[Node]:
        if root == None:
            return None
        
        if root.left == None:
            return root

        return self._leftDfs(root.left)

    def insert(self, key: int, val: int) -> None:
        def dfsInsert(root: Optional[Node], node: 'Node') -> 'Node':
            if root == None:
                return node
            
            if node.key < root.key:
                root.left = dfsInsert(root.left, node)
            elif node.key > root.key:
                root.right = dfsInsert(root.right, node)
            else:
                root.val = node.val
            
            return root
        
        node = Node(key, val)
        self.root = dfsInsert(self.root, node)

    def get(self, key: int) -> int:
        target = self._dfs(self.root, key)
        
        return target.val if target != None else -1

    def getMin(self) -> int:
        minNode = self._leftDfs(self.root)
        
        return minNode.val if minNode != None else -1

    def getMax(self) -> int:
        def rightDfs(root: 'Node') -> int:
            if root == None:
                return -1
            
            if root.right == None:
                return root.val

            return rightDfs(root.right)
        
        return rightDfs(self.root)

    def remove(self, key: int) -> None:
        def dfsRemove(root: Optional[Node], key: int) -> Optional[Node]:
            if root == None:
                return None
            
            if key < root.key:
                root.left = dfsRemove(root.left, key)
            elif key > root.key:
                root.right = dfsRemove(root.right, key)
            else:
                if root.left == None:
                    return root.right
                elif root.right == None:
                    return root.left
                min_node = self._leftDfs(root.right)
                root.key, root.val = min_node.key, min_node.val
                root.right = dfsRemove(root.right, min_node.key)
            return root
        
        self.root = dfsRemove(self.root, key)

    def getInorderKeys(self) -> List[int]:
        def dfs(root: 'Node') -> List[int]:
            if root == None:
                return []

            left = dfs(root.left)
            right = dfs(root.right)

            return left + [root.key] + right
        
        return dfs(self.root)