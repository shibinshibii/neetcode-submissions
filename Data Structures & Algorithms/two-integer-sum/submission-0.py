class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for index,value in enumerate(nums):
            complement = target - value

            if complement in dic:
                return [dic[complement],index]
            dic[value] = index