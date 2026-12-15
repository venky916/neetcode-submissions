class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i , j = 0, len(nums)-1

        if j<0:
            return i

        while i<j:

            while i<j and  nums[i]!=val:
                i+=1
            
            while i<j and nums[j] ==val:
                j-=1

            nums[i],nums[j] = nums[j],nums[i]
           
        if nums[i] == val:
            return i
        else:
            return i+1
                
        
                    