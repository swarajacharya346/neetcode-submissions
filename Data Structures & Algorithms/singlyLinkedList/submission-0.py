class LinkedList:

    def __init__(self):
        self.value = None
        self.next = None
        self.length = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1

        p = self
        for i in range(index):
            p = p.next

        return p.value

    def insertHead(self, val: int) -> None:
        if self.length == 0:
            self.value = val
        else:
            p = LinkedList()
            p.value = self.value
            p.next = self.next

            self.next = p
            self.value = val

        self.length += 1

    def insertTail(self, val: int) -> None:
        if self.length == 0:
            self.value = val
        else:
            p = self
            while p.next is not None:
                p = p.next

            new_node = LinkedList()
            new_node.value = val
            p.next = new_node

        self.length += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.length:
            return False

        if index == 0:
            if self.length == 1:
                self.value = None
                self.next = None
            else:
                self.value = self.next.value
                self.next = self.next.next
        else:
            p = self

            for i in range(index - 1):
                p = p.next

            p.next = p.next.next

        self.length -= 1
        return True

    def getValues(self) -> List[int]:
        result = []
        p = self

        for i in range(self.length):
            result.append(p.value)
            p = p.next

        return result
