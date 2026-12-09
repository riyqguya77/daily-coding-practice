"""Day 9: linked list（链表：反转单链表）.

实现一个简单的单链表节点类，并用三指针迭代法原地反转链表：
prev 指向已反转部分，cur 指向待处理节点，每步先保存 cur.next，
再把 cur.next 指向 prev，最后同时前进。
"""


class ListNode:
    def __init__(self, value: int, next: "ListNode | None" = None):
        self.value = value
        self.next = next


def build(values: list[int]) -> "ListNode | None":
    head: "ListNode | None" = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: "ListNode | None") -> list[int]:
    result: list[int] = []
    while head is not None:
        result.append(head.value)
        head = head.next
    return result


def reverse(head: "ListNode | None") -> "ListNode | None":
    prev: "ListNode | None" = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


if __name__ == "__main__":
    print(to_list(reverse(build([1, 2, 3, 4, 5]))))


assert to_list(reverse(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
assert to_list(reverse(build([1]))) == [1]
assert to_list(reverse(build([]))) == []
assert to_list(reverse(build([1, 2]))) == [2, 1]
assert to_list(build([3, 1, 4])) == [3, 1, 4]
assert to_list(reverse(reverse(build([1, 2, 3])))) == [1, 2, 3]
