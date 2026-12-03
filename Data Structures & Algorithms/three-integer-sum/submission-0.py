class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        固定三元组最左边的i，作为loop里的对象；
        在loop里寻找 sum ==  -nums[i]的 nums[j] 和 nums[k]
         双指针j在左边，k在右边，如果j数和k树的和小于 -nums[i]， 右移j；反之，左移k
        """

        # 1. 新建output列表，给array排序
        output = []
        nums = sorted(nums)

        # 2. 建立比较的循环

        for i in range(len(nums)):

            # 外层 i 去重：
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # 在i的右侧新建两个pointer： j和k
            j = i + 1
            k = len(nums) - 1

            # 开始令j数和k树的sum等于 -nums[i]：
            while j < k:
                summ = nums[j] + nums[k]

                # 若summ比目标和小，右移左指针
                if summ < -nums[i]:
                    j += 1

                # 若summ比目标和大，左移右指针
                elif summ > -nums[i]:
                    k -= 1

                # 若summ刚好等于目标和，添加这三个数到output列表里：
                else:
                    output.append(
                        [nums[i], nums[j], nums[k]]
                    )
                    # 两个指针继续向各自的方向移动：
                    j += 1
                    k -= 1

                    # 内层j和k去重：和上一把的两个指针比较：
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
        return output

                    

                



        
        