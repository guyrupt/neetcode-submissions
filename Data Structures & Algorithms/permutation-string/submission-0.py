class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
    
        s1_fp = [0] * 26
        for c in s1:
            s1_fp[ord(c) - ord('a')] += 1

        l = 0
        s2_fp = [0] * 26
        for r in range(len(s2)):
            s2_fp[ord(s2[r]) - ord('a')] += 1
            if (r - l + 1) == len(s1):
                if s1_fp == s2_fp:
                    return True
                s2_fp[ord(s2[l]) - ord('a')] -= 1
                l += 1

        return False