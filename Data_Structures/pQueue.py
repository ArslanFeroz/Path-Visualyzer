
class pNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class pQueue:
    def __init__(self):
        self.head = None

    def sort(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next is not None:
                if current.data[0] > current.next.data[0]:
                    current.data, current.next.data = current.next.data, current.data
                    swapped = True
                current = current.next


    def isempty(self):
        return self.head == None

    def eneque(self, data):
        if self.head  is None:
            self.head = pNode(data)
            return

        new_node = pNode(data)
        new_node.next = self.head
        self.head = new_node
        self.sort()

    def dequeue(self):
        if self.head is None:
            return None

        val = self.head.data
        self.head = self.head.next
        return val

    def print(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print()



