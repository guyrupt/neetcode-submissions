class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        m = {}
        for c in s:
            m[c] = m.get(c, 0) + 1
        for c in t:
            m[c] = m.get(c, 0) - 1
        for v in m.values():
            if v != 0: return False
        return True
