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
# Create a tree
A = Node(1)
B = Node(2)
C = Node(3)
D = Node(4)
E = Node(5)
F = Node(6)
A.children = [B, C, D]
B.children = [E]
D.children = [F]
# Run BFS
print("BFS traversal of the tree:")
bfs(A)