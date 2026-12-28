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
        

        def rec(l,s,e):

            if e-s+1==1:
                return l[s]
            
            newList=[]

            while s<e:
                ans = merge(l[s],l[e])
                newList.append(ans)
                s+=1
                e-=1
            
            if s==e:
                newList.append(l[s])
            
            return rec(newList,0,len(newList)-1)

        if not lists:
            return None

        return rec(lists,0,len(lists)-1)


            


