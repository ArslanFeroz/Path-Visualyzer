
class sNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.head = None


    def push(self, data):
        new_node = sNode(data)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.head is None:
            return None

        val = self.head.data
        self.head = self.head.next
        return val

    def peek(self):
        if self.head is None:
            return None
        else:
            return self.head.data

    def print(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end = " -> ")
            temp = temp.next



