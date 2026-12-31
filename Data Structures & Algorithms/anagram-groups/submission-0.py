class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def getFingerprint(s) -> List[int]:
            fp = [0] * 26
            for c in s:
                fp[ord(c) - ord('a')] += 1
            return fp
        m = {}
        for s in strs:
            fp = tuple(getFingerprint(s))
            if fp not in m: m[fp] = []
            m[fp].append(s)
        
        return [val for val in m.values()]