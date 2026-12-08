class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            char = [0] * 26

            for ch in s:
                char[ord(ch) - ord('a')] += 1
            
            res[tuple(char)].append(s)
        
        return list(res.values())