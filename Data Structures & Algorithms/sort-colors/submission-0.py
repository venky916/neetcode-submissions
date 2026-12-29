class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        bucket=[0]*3

        for val in nums:
            bucket[val]+=1
        
        i=0
        j=0
        while i<len(nums) and j<3:
            while bucket[j]!=0:
                nums[i] = j
                bucket[j]-=1
                i+=1
            j+=1
        
        