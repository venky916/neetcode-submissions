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
            array.append((interval.start,1))
            array.append((interval.end,-1))
        array.sort(key=lambda x:(x[0],x[1]))

        count=0
        max_room=0
        for t in array:
            count+=t[1]
            max_room=max(max_room,count)
            
        return max_room
        


        

                
                



        