class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        counts = [0] * 26

        for c_s, c_t in zip(s, t):
            counts[ord(c_s) - ord('a')] += 1
            counts[ord(c_t) - ord('a')] -= 1
        
        return all(count == 0 for count in counts)