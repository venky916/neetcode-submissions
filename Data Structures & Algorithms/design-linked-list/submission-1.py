class SLL:
    def __init__(self,val=0) -> None:
        self.val=val
        self.next= None

class MyLinkedList:

    def __init__(self):
        self.head = SLL(-1)
        self.size = 0       

    def get(self, index: int) -> int:
        if index>=self.size:
            return -1

        curr = self.head.next

        for _ in range(index):
            curr = curr.next
        
        return curr.val

    def addAtHead(self, val: int) -> None:

        newNode= SLL(val)
        nextNode = self.head.next
        prevNode=self.head

        newNode.next = nextNode
        prevNode.next = newNode

        self.size+=1
      

    def addAtTail(self, val: int) -> None:

        curr = self.head

        for _ in range(self.size):
            curr = curr.next

        newNode= SLL(val)
        nextNode = None
        prevNode=curr

        newNode.next = nextNode
        prevNode.next = newNode
        self.size+=1
        

    def addAtIndex(self, index: int, val: int) -> None:

        if index>self.size:
            return 

        curr= self.head

        for _ in range(index):
            curr = curr.next 

        newNode= SLL(val)
        nextNode = curr.next
        prevNode=curr

        newNode.next = nextNode
        prevNode.next = newNode
        self.size+=1


        
    def deleteAtIndex(self, index: int) -> None:

        if index>=self.size:
            return 
        
        curr = self.head

        for _ in range(index):
            curr = curr.next

        curr.next = curr.next.next
        self.size-=1


        


        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)