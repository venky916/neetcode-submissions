class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i=-1
        k=0
        j=len(nums)

        while k<j:
            if nums[k] ==0:
                nums[i+1],nums[k] = nums[k], nums[i+1]
                i+=1
                k+=1

            elif nums[k] ==1:
                k+=1
            else:
                nums[j-1],nums[k] = nums[k],nums[j-1]
                j-=1
            
        