class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        storeValues = nums
        for i in range(len(nums)):
            for storeValues[i] in nums:
                if  storeValues[i]==nums:
                    return True
        return False