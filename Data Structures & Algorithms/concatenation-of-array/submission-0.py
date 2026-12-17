class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        originalLength = len(nums)
        counter = 0
        while (counter < originalLength):
            nums.append(nums[counter])
            counter += 1
        return nums