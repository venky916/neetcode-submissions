class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        length = len(arr)
        max_right =arr.copy()
        max_right.append(-1)
        print(max_right)


        for i in range(length-1,-1,-1):
            max_right[i] = max(max_right[i],max_right[i+1])
        
        return max_right[1:]


