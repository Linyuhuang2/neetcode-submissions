class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # create prefix and suffix product list:
        prefix = []
        suffix = []

        # 1. prefix product
        prod = 1 
        
        for i in range(len(nums)):
            if i != 0:
                prod *= nums[i - 1]
            prefix.append(prod)

        # 2. suffix
        prod = 1

        for i in reversed(range(len(nums))):
            if i != len(nums) - 1:
                prod *= nums[i + 1]
            suffix.append(prod)

        # reverse the suffix to fix the index order
        suffix.reverse()

        # 3. make the output
        output = []
        for i in range(len(nums)):
            output.append(
                prefix[i] * suffix[i]
            )
        return output
        



        
        