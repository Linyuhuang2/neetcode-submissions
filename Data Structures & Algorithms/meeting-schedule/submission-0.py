"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        # 给intervals sort
        intervals.sort(key=lambda i: i.start) # 按lambda函数返回值sort
        # 对array of meeting time interval objects 遍历：
        for i in range(1, len(intervals)):
            i1 = intervals[i - 1]
            i2 = intervals[i]

            # 定义冲突条件：
            if i2.start < i1.end:
                return False
        
        return True

