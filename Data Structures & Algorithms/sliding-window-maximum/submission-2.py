from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """
        * 需要一个单调列表q，记录可能是窗口内最大整数的数的下标；q[0]最大，依次递减。
        * 滑动窗口，记录窗口内的最大整数的下标，放到单调列表q；
        保证q内index所代表的整数是单调的，q[0]是最大的整数，窗口每次滑动，把窗口内最大整数的index放入q，把当前的q[0]放入res；

        """

        # 新建指针，变量
        res = [] # 存放每一个窗口的最大整数
        q = deque() # 存放可能是最大值的数字的index

        # 使用单调队列 deque 
        for r in range(len(nums)):
            # 维护单调递减：把队尾<=当前新元素的index弹出
            while q and nums[q[-1]] <= nums[r]:
                q.pop() # 弹出队尾新元素
            
            # 把r对应的数字的index （也就是r本人）加入q
            q.append(r)

            l = r - k + 1 # 定义左指针
            if q[0] < l: 
                q.popleft() # 若q第一个index比当前左指针index还小，弹出q第一个index
            if r + 1 >= k: 
                res.append(nums[q[0]]) # 窗口长度到达k时，将q中第一个index的数加入res


        return res 

