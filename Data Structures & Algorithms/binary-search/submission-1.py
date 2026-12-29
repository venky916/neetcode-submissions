class Solution:
    def search(self, nums: List[int], target: int) -> int:
        s=0
        e = len(nums)-1

        def rec(s,e):
            if s>e:
                return -1
                
            mid = (s+e)//2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return rec(mid+1,e)
            else:
                return rec(s,mid-1)
            
        return rec(s,e)