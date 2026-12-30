class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # lower bound first index value greater than or equal to the target
        s=0
        e = len(nums)

        while s<e:
            mid = (s+e)//2

            if nums[mid] >= target:
                e=mid
            else:
                s=mid+1
        # now s==e  and s is first occurence
        if 0<=s<len(nums) and nums[s] == target:
            return s
        else:
            return -1
        