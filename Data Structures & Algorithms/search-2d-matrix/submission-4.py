class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binarySearch(arr):

            s= 0
            e= len(arr)-1

            while s<=e:
                mid =(s+e)//2

                if arr[mid] == target:
                    return True
                elif arr[mid] < target:
                    s= mid+1
                else:
                    e= mid-1
            
            return False
        

        def findRow():

            row = len(matrix)

            s= 0 
            e= row-1

            while s<=e:

                mid = (s+e)//2

                if matrix[mid][-1] < target:
                    s  = mid+1
                elif matrix[mid][0] > target:
                    e= mid-1
                else:
                    return mid
            
            return -1

        searchRow = findRow()

        if searchRow == -1:
            return False

        arr = matrix[searchRow]
        
        return binarySearch(arr)
                


