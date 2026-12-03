class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            ost = target-nums[i]
            if d.get(ost, None)!=None:
                return [d[ost],i]
            d[nums[i]]=i
        return [-1]


