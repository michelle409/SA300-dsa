class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def split_list(head, k):
    length = 0
    current = head

    while current:
        length += 1
        current = current.next

    base_size = length // k
    extra = length % k

    result = []
    current = head

    for i in range(k):
        part_head = current
        part_size = base_size

        if i < extra:
            part_size += 1

        for j in range(part_size - 1):
            if current:
                current = current.next

        if current:
            next_part = current.next
            current.next = None
            current = next_part

        result.append(part_head)

    return result


def display_parts(parts):
    for part in parts:
        current = part

        while current:
            print(current.val, end=" -> ")
            current = current.next

        print("None")


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head.next.next.next.next.next = Node(6)
head.next.next.next.next.next.next = Node(7)

parts = split_list(head, 3)
display_parts(parts)