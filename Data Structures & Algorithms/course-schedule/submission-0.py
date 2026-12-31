class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
 
        """ 核心： 判断prerequisites（作为graph存在）里面有没有loop
        """
        # 把每门课和他的要求做成邻接表
        premap = {i: [] for i in range(numCourses)}
        # 放入先修课
        for crs, pre in prerequisites:
            premap[crs].append(pre)
        
        # 2. visited 记录
        visiting = set()

        # 3. 定义dfs函数找pre里面的loop
        def check(crs):
            # 1)crs就在visiting名单里：有loop
            if crs in visiting:
                return False
            # 2)crs不需要先修课：无loop
            if premap[crs] == []:
                return True
            # 3)其他情况：开始正常搜索
            visiting.add(crs)
            # 对他的每个先修课进行loop
            for pre in premap[crs]:
                if not check(pre):
                    return False # 只要pre graph里发现一个loop，返回False
            # 如果loop跑完 说明pre graph没有loop
            visiting.remove(crs) # 把crs从visited记录中去掉
            premap[crs] = [] # 查完的crs，直接把他的先修课list清空

            return True

        # 4. call dfs函数查课程
        for crs in range(numCourses):
            if not check(crs):
                return False
        return True

        