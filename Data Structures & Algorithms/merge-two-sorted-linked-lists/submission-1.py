# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head=None
        if list1 and list2:
            head = list1 if list1.val < list2.val else list2
        elif list1:
            head = list1
        else:
            head = list2

        while list1 and list2:
            if list1.val < list2.val:

                if list1.next and list1.next.val < list2.val:
                    list1 = list1.next
                else:
                    nextNode = list1.next
                    list1.next = list2
                    list1 = nextNode
            
            else:
                if list2.next and list2.next.val <= list1.val:
                    list2 = list2.next
                else:
                    nextNode = list2.next
                    list2.next = list1
                    list2= nextNode
        
        return head
        