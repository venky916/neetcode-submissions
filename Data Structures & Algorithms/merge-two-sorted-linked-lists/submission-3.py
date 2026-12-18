# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
       
        def recursive(list1,list2):

            if list1 and list2:

                if list1.val < list2.val:
                    list1.next = recursive(list1.next,list2)
                    return list1
                else:
                    list2.next = recursive(list1,list2.next)
                    return list2
            elif list1:
                return list1
            else:
                return list2
        
        return recursive(list1,list2)


       
        