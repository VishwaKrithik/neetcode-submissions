class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        nums = [(pos, spe) for pos, spe in zip(position, speed)]

        nums = sorted(nums, key = lambda x:x[0], reverse = True)

        count = 0

        max_time = 0

        for pos, speed in nums:
            time = (target - pos) / speed

            if time > max_time:
                count += 1
                max_time = time
        
        return count