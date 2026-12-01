class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        一直测试左指针+右指针 两个index的数字的和。大于target就左移右指针，小于target就右移左指针。
        """

        # 新建两个pointer
        l, r = 0, len(numbers) - 1

        # 开始比较：
        while l < r: 
            curr_sum = numbers[l] + numbers[r] 

            # 等于target了：
            if curr_sum == target:
                return [l + 1, r + 1]
            # 大于target了：
            elif curr_sum > target:
                r -= 1
            # 小于target了：
            else:
                l += 1