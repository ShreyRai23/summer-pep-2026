class TreeNode:
    def __init__(self, value):
        self.value = value
        self.next = None


def count_nodes(head):
    if head is None:
        return 0

    count = 1
    current = head.next

    while current != head:
        count += 1
        current = current.next

    return count


if __name__ == "__main__":
    first = TreeNode(1)
    second = TreeNode(2)
    third = TreeNode(3)

    first.next = second
    second.next = third
    third.next = first

    print(count_nodes(first))