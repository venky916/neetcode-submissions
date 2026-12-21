class DLL:
    def __init__(self,val=0) -> None:
        self.val=val
        self.next= None
        self.prev=None

class MyLinkedList:

    def __init__(self):
        self.head = DLL(0)
        self.tail=DLL(0)
        self.head.next=self.tail
        self.tail.prev = self.head        

    def get(self, index: int) -> int:

        curr = self.head.next
        i=0

        while curr!=self.tail and i<index:
            curr= curr.next
            i+=1
        
        if curr==self.tail:
            return -1
        else:
            return curr.val

        

    def addAtHead(self, val: int) -> None:

        newNode= DLL(val)
        newNode.next = self.head.next
        newNode.prev=self.head

        self.head.next.prev= newNode

        self.head.next = newNode        

    def addAtTail(self, val: int) -> None:

        newNode=DLL(val)

        newNode.next = self.tail
        newNode.prev=self.tail.prev

        self.tail.prev.next = newNode

        self.tail.prev = newNode
        

    def addAtIndex(self, index: int, val: int) -> None:

        newNode= DLL(val)

        curr = self.head
        i=0

        while curr!=self.tail and i<index:
            curr = curr.next
            i+=1
        
        if curr==self.tail:
            return -1
        else:
            newNode = DLL(val)

            newNode.next = curr.next
            newNode.prev = curr.next.prev

            curr.next.prev= newNode
            curr.next = newNode


        
    def deleteAtIndex(self, index: int) -> None:

        curr = self.head
        i=0

        while curr!=self.tail and i<index:
            curr = curr.next
            i+=1
        
        if curr.next ==self.tail:
            return -1
        else:

            nextNode = curr.next.next

            nextNode.prev= curr
            curr.next = nextNode

        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)