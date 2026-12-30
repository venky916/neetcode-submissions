class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        rows = len(matrix)
        cols = len(matrix[0])

        s=0
        e=cols-1

        while s<rows and e>=0:
            if matrix[s][e] == target:
                return True
            elif matrix[s][e] > target:
                e -=1
            else:
                s +=1
        
        return False
