"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sortedIntervals = sorted(intervals, key=lambda i: i.start)
        i = 1
        while i < len(intervals):
            prevEnd = sortedIntervals[i-1].end
            currStart = sortedIntervals[i].start
            if currStart < prevEnd:
                return False
            i+=1
        return True