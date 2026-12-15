class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        numsLength = len(nums)
        ans = [0]*(2*numsLength)

        for i in range(numsLength):
            ans[i] = nums[i]
            ans[i+numsLength]= nums[i]

        return ans
