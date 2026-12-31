class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        # start left and right at index 0
        # greedly shift the right till we can't
        # in this case it is when we got a repeating char
        # when that happens, we shift the left till we don't get repeating char
        # repeat, until the right is at the end of str
        res = 0
        curr_set = set()
        while r < len(s):
            c = s[r]
            while c in curr_set:
                c_l = s[l]
                curr_set.remove(c_l)
                l += 1
            curr_set.add(c)
            res = max(res, r - l + 1)
            r += 1
        return res