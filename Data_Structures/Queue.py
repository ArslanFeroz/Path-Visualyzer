
class qNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.head = None

    def isempty(self):
        return self.head == None


    def enqueue(self, data):
        if self.head is None:
            self.head = qNode(data)
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = qNode(data)

    def dequeue(self):
        if self.head is None:
            return None

        val = self.head.data
        self.head = self.head.next
        return val

    def getFront(self):
        if self.head is None:
            return None
        return self.head.data

    def print(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end = " -> ")
            temp = temp.next
        print()


