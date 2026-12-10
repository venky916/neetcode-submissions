"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        timeLine=[0]*(10**7)

        for interval in intervals:
            start,end=interval.start,interval.end
            timeLine[start]+=1
            timeLine[end]-=1
        
        prefixSum=0
        min_meet=0

        for i in range(100002):
            prefixSum+=timeLine[i]
            min_meet=max(min_meet,prefixSum)
        
        return min_meet

