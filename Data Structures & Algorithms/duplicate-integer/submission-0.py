class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        for item in nums:
            if item in seen:
                return True
            elif item not in seen:
                seen[item] = True
        return False
        