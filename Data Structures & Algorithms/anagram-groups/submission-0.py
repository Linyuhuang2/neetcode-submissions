from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group = defaultdict(list)

        for str in strs:
            key = "".join(sorted(str))
            group[key].append(str)

        return list(group.values())

        

