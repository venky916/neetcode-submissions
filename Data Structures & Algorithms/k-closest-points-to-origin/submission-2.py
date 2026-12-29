import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        def eucD(point):
            x=point[0]
            y=point[1]
            return x**2 + y**2
        

        def quickSelct(s,e):

            if s>e:
                return 
                
            pivot = arr[e]
            pivotDist = eucD(pivot)

            i=s
            j=s

            while j<e:
                if eucD(arr[j]) <= pivotDist:
                    arr[i],arr[j] = arr[j],arr[i]
                    i+=1
                    j+=1
                else:
                    j+=1
                
            
            arr[i],arr[e] = arr[e],arr[i]

            if i == k:
                return
            
            elif i>k:
                return quickSelct(s,i-1)
            else:
                return quickSelct(i+1,e)

        arr= points

        quickSelct(0,len(arr)-1)
        return arr[:k]
        