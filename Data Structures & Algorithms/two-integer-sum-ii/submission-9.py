class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums) - 1

        while left < right:
            s = nums[left] + nums[right]

            if s == target:
                return [left + 1, right + 1]
            
            if s < target:
                left += 1
            else:
                right -= 1
        
        return [-1, -1]