"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq 
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        array=[]

        for interval in intervals:
            array.append((interval.start,'s'))
            array.append((interval.end,'e'))
        array.sort(key=lambda x:x[0])
        ans=0
        max_room=0
        for _,c in array:
            if c=='s':
                ans+=1
                max_room=max(max_room,ans)
            else:
                ans-=1
        return max_room
        


        

                
                



        