class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt =0
        max_cnt =0

        for i in range(len(nums)):
            if nums[i] ==1:
                cnt+=1
            elif nums[i]==0 and nums[i-1]==0:
                continue
            else:
                max_cnt = max(max_cnt,cnt)
                cnt=0
        
        return max(max_cnt,cnt)
        