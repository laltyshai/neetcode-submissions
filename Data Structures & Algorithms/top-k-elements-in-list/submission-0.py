from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) ->List[int]:
        d=defaultdict(int)
        for i in nums:
            d[i]+=1
        ranked = sorted(d.keys(), key=lambda x: d[x], reverse=True)
        return ranked[:k]