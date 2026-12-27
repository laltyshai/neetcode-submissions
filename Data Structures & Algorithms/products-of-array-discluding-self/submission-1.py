class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        all=1
        for i in nums:
            all*=i
        for i in range(len(nums)):
            copy=all
            el=nums[i]
            if el!=0:
                res.append(int(copy/el))
            else:
                c=1
                for j in range(len(nums)):
                    if i!=j:
                        c*=nums[j]
                res.append(c)
        return res