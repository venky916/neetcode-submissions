class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        length = len(arr)
        for i in range(length):

            max_right = -1

            for j in range(i+1,length):
                max_right = max(max_right,arr[j])

            arr[i]= max_right
            
        return arr         