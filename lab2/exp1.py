from collections import deque

class Node:
    def __init__(self, data):
        self.value = data
        self.children = []

def bfs_search(root, target):
    if not root:
        return None

    queue = deque([root])

    while queue:
        current_node = queue.popleft()

        print(f"Visiting: {current_node.value}")

        if current_node.value == target:
            print(f"Node '{target}' found")
            return current_node

        for child in current_node.children:
            queue.append(child)

    print(f"Node '{target}' not found")
    return None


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

# Run BFS Search
print("Searching in tree using BFS:")

result = bfs_search(A, 'E')

if result:
    print(f"Search successful: Node '{result.value}' exists")
else:
    print("Search unsuccessful: Node not found")