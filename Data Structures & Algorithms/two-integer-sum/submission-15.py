class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        
        for i in range(len(nums)):
            res = target - nums[i]
            if res in seen and seen[res] != i:
                return [seen[res], i]
            seen[nums[i]] = i
        
        return []
        

            
            