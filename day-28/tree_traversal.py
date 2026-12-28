"""Day 28: Binary tree traversal.

Iterative in-order traversal with an explicit stack (no recursion
limit issues), plus a level-order (BFS) traversal using a queue.
Both visit every node once: O(n) time, O(n) worst-case space.
"""

from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(root):
    result, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        result.append(node.value)
        node = node.right
    return result


def level_order(root):
    if root is None:
        return []
    result, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


if __name__ == "__main__":
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    print(inorder(tree))  # [1, 2, 3, 4, 5, 6, 7]
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert level_order(tree) == [4, 2, 6, 1, 3, 5, 7]
    assert inorder(None) == [] and level_order(None) == []
    assert inorder(Node(1)) == [1]
    skewed = Node(1, None, Node(2, None, Node(3)))
    assert inorder(skewed) == [1, 2, 3]
    print("all tests passed")
