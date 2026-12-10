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
        n=len(intervals)
        if n==0:
            return 0

        pq=[]
        heapq.heappush(pq,intervals[0].end)

        for interval in intervals[1:]:
            start=interval.start
            end=interval.end

            if pq[0]<=start:
                heapq.heappop(pq)
            heapq.heappush(pq,end)
        return len(pq)


        

                
                



        