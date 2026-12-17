# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        def recursive(prevNode,head):

            if head:
                nextNode = head.next
                head.next = prevNode

                return recursive(head,nextNode)
            else:
                return prevNode
        
        return recursive(None,head)


        