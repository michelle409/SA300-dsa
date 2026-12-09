class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_head(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def add_tail(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def get(self, index):
        current = self.head
        count = 0

        while current:
            if count == index:
                return current.value

            current = current.next
            count += 1

        return -1

    def add_at_index(self, index, value):
        if index < 0:
            return

        if index == 0:
            self.add_head(value)
            return

        current = self.head
        count = 0

        while current and count < index - 1:
            current = current.next
            count += 1

        if current is None:
            return

        new_node = Node(value)
        new_node.next = current.next
        current.next = new_node

    def delete_at_index(self, index):
        if index < 0 or self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        current = self.head
        count = 0

        while current.next and count < index - 1:
            current = current.next
            count += 1

        if current.next:
            current.next = current.next.next

    def display(self):
        current = self.head

        while current:
            print(current.value, end=" -> ")
            current = current.next

        print("None")


ll = LinkedList()

ll.add_head(10)
ll.add_tail(20)
ll.add_tail(30)
ll.add_at_index(1, 15)

ll.display()

print("Value at index 2:", ll.get(2))

ll.delete_at_index(1)
ll.display()