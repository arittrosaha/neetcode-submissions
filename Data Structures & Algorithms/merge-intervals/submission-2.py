class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sortedIntervals = sorted(intervals, key = lambda i : i[0])
        nonOverLapping = [sortedIntervals[0]] if len(sortedIntervals) else []
        for i in range(1, len(sortedIntervals)):
            prevEnd = nonOverLapping[-1][1]
            currStart = sortedIntervals[i][0]
            if currStart <= prevEnd:
                newStart = min(nonOverLapping[-1][0], sortedIntervals[i][0])
                newEnd = max(nonOverLapping[-1][1], sortedIntervals[i][1])
                nonOverLapping[-1] = [newStart, newEnd]
            else:
                nonOverLapping.append(sortedIntervals[i])
        return nonOverLapping