class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = defaultdict(int)
        
        for c in t:
            t_count[c] += 1
        

        match = 0
        should_match = len(t_count.keys())

        res = s + s
        # print('should', should_match)
        l = 0
        s_count = defaultdict(int)
        for r, c in enumerate(s):
            s_count[c] += 1
            if c in t_count and s_count[c] == t_count[c]:
                match += 1
            # print('match:', match)
            while match == should_match:
                res = min(res, s[l: r + 1], key=len)
                # print('l:', s[l], 'r:', s[r])
                s_count[s[l]] -= 1
                if s[l] in t_count and s_count[s[l]] == t_count[s[l]] - 1:
                    match -= 1
                l += 1

        return res if res != s + s else ''




