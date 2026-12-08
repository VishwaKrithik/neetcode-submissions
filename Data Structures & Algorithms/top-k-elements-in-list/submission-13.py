class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = Counter(nums)
        freq = [[] for _ in range(len(nums) + 1)]

        for i, v in count.items():
            freq[v].append(i)
        
        res = []

        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]:
                if len(res) < k:
                    res.append(num)
        
        return res