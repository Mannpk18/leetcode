class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n=len(nums)
        hashset=dict()
        for i in range(n):
            res=target-nums[i]
            
            if res in hashset:
                return [i, hashset[res]]
            hashset[nums[i]]=i
        
        return [-1,-1]
        