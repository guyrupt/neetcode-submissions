class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        res = 0

        char_count = defaultdict(int)
        for r, c in enumerate(s):
            char_count[c] += 1
            top_char_count = max(char_count.values())
            while (r - l + 1) > k + top_char_count:
                char_count[s[l]] -= 1
                if char_count[s[l]] == 0:
                    del char_count[s[l]]
                l += 1

            res = max(res, r - l + 1)

        return res