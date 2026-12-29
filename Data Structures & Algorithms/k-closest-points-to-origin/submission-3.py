class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def dist(point):
            x= point[0]
            y=point[1]

            return x**2+y**2
        
        def partition(s,e):
            i=s
            pivotDist= dist(points[e])

            for j in range(s,e):
                if dist(points[j])<=pivotDist:
                    points[i],points[j] = points[j],points[i]
                    i+=1
            
            points[i],points[e] = points[e],points[i]
            return i
        

        s= 0
        e= len(points)-1

        pivot = len(points)

        while pivot != k:
            pivot = partition(s,e)

            if pivot<k:
                s= pivot+1
            else:
                e= pivot-1
        
        return points[:k]

        