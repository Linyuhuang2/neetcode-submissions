from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # make a empty dict, store the integer as key, the count as value
        # look into the dict keys for current num in nums, 
        # if False, this num appears the first time, add it into the key, value + 1 
        # if Ture, this num is already in the dict key, value + 1, return Ture
        seen = defaultdict(list)

        # look into the dict keys for current num in nums,
        for num in nums:
            if num in seen.keys():
                seen[num] += 1
                return True
            else:
                seen[num] = 1
        return False        


