import weakref
class Node:
    def __init__(self, v): self.value = v
    def __repr__(self): return f"Node({self.value})"
node = Node(10)
weak_node = weakref.ref(node)
print(weak_node())
