class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        compare_s = Counter(s)
        compare_t = Counter(t)

        return compare_s == compare_t

        