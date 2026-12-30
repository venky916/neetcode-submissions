class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # upper bound first index value greater than the target
        s=0
        e = len(nums)

        while s<e:
            mid = (s+e)//2

            if nums[mid] <= target:
                s=mid+1
            else:
                e=mid
        # now s==e  and s is first index > target

        if nums[s-1] == target:
            return s-1
        else:
            return -1
        