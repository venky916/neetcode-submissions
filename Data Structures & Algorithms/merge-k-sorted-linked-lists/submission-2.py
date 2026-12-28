# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        def merge(l1,l2):

            dummy= ListNode(-1)
            curr= dummy

            while l1 and l2:

                if l1.val <= l2.val:
                    curr.next = l1
                    l1=l1.next
                else:
                    curr.next = l2
                    l2=l2.next
                
                curr = curr.next
            
            if l1:
                curr.next = l1

            if l2:
                curr.next = l2
            
            return dummy.next
        
        if not lists:
            return None
            
        merged=lists

        while len(merged) !=1:

            newList=[]
            length = len(merged)

            for i in range(0,length,2):
                if i+1<length:
                    b= merged[i+1]
                else:
                    b= None
                ans = merge(merged[i],b)
                newList.append(ans)
            
            merged= newList
        
        return merged[0]




            


