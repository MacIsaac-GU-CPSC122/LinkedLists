class _Node:
    def __init__(self, item:object, next: object = None):
        self._item = item
        self._next = next

class CirclularLinkedList:
    def __init__(self):
        self._tail = None

    def __str__(self) -> str:
        s = "head->"
        if self._tail is None:
            return "head->None"
        curr_node = self._tail._next
        while curr_node is not self._tail:
            s += str(curr_node._item)
            s += "->"
            curr_node = curr_node._next
        s += str(curr_node._item)
        s += "->head"
        return s

    def add_to_back(self, item: object) -> None:
        new = _Node(item)
        if self._tail is None:
            self._tail = new
            new._next = new
        else:
            head = self._tail._next
            self._tail._next = new
            self._tail = new
            new._next = head
    def play_next(self):
        if self._tail is not None:
            self._tail = self._tail._next

def main():
    # sll = CirclularLinkedList()
    # print(sll)
    # sll.add_to_back(5)
    # print(sll)
    # sll.add_to_back(7)
    # print(sll)
    playlist = CirclularLinkedList()
    playlist.add_to_back("smooth")
    playlist.add_to_back("party rock")
    playlist.add_to_back("twist")
    print(playlist)
    playlist.play_next()
    playlist.play_next()
    print(playlist)
    print("deleting")


if __name__ == "__main__":
    main()