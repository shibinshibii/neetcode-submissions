class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [None] * (len(nums)*2)
        for index,num in enumerate(nums):
            ans[index] = ans[index + len(nums) ] = num
        return ans