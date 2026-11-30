class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # 1. 统计每个独特整数（key）及其频次（value）放入字典count
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        # 2. 按照频次（value）降序排列count字典中的键值对
        sorted_dict = dict(
            sorted(count.items(),
            key = lambda item: item[1],
            reverse=True)
        )

        # 3. 取出前k个key
        top_k = []
        for key in sorted_dict.keys():
            top_k.append(key)
            if len(top_k) == k:
                break
        
        return top_k