from collections import deque

class Node:
    def __init__(self, data):
        self.value = data
        self.children = []

def bfs(root):
    if not root:
        return

    queue = deque([root])

    while queue:
        current_node = queue.popleft()
        print(current_node.value, end=" ")

        for child in current_node.children:
            queue.append(child)
        print(f"Node'{target}'not found")
        return

# Create a tree  
A = Node('A')
B = Node('B')
C = Node('C')
D = Node('D')
E = Node('E')
F = Node('F')

A.children = [B, C, D]
B.children = [E]
D.children = [F]

# Run BFS
print("BFS traversal of the tree:")
bfs(A)
print("Searching in tree using BFS:")
