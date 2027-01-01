class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        result = []
        i = 0
        n = len(intervals)
        new_start, new_end = newInterval[0], newInterval[1]

        # 1. Add all intervals that end before newInterval starts
        while i < n and intervals[i][1] < new_start:
            result.append(intervals[i])
            i += 1

        # 2. Merge all overlapping intervals with newInterval
        while i < n and intervals[i][0] <= new_end:
            new_start = min(new_start, intervals[i][0])
            new_end = max(new_end, intervals[i][1])
            i += 1
        result.append([new_start, new_end])

        # 3. Add all remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result