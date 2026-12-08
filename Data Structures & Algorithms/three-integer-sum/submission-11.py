class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        res = []

        for k in range(len(nums) - 2):
            if nums[k] > 0:
                break
            if k > 0 and nums[k] == nums[k - 1]:
                continue
            
            left, right = k + 1, len(nums) - 1

            while left < right:
                s = nums[k] + nums[left] + nums[right]

                if s == 0:
                    res.append([nums[k], nums[left], nums[right]])

                    left += 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    

                elif s > 0:
                    right -= 1

                    while right > left and nums[right] == nums[right + 1]:
                        right -= 1
                
                else:
                    left += 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        
        return res