class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        first = self.binary_search_first(nums,target)
        last = self.binary_search_last(nums,target)

        return [first,last]
    def binary_search_first(self,nums, target):

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                if mid == 0 or nums[mid-1] != target:
                    return mid
                else:
                    right = mid - 1

            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1


    def binary_search_last(self,nums,target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                if mid == (len(nums)-1) or nums[mid+1] != target:
                    return mid
                else:
                    left = mid + 1

            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1