class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        leng = len(nums)
        k=leng
        for i in range(leng):
            if nums[i] == val:
                found=0
                for j in range(i+1,leng):
                    if nums[j] !=val:
                        nums[i],nums[j] = nums[j],nums[i]
                        found=1
                if found ==0:
                    k=i
                    break
        return k
                
        
                    