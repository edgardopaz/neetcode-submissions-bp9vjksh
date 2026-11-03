class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            val = target - nums[i]

            if nums[i] not in seen:
                seen[nums[i]] = i
            
            if val in seen and i != seen[val]:
                return [seen[val], i]
        

            
            