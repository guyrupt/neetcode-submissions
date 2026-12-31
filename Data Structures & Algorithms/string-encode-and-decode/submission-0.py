class Solution:
    

    def encode(self, strs: List[str]) -> str:
        return ''.join(map(lambda x: '{' + str(len(x)) + '}' + x, strs))

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        # print(s)
        while i < len(s):
            word_l = 0
            j = i
            if s[i] == '{':
                while s[j] != '}':
                    j += 1
            # print(s[i + 1: j], i, j)
            word_l = int(s[i + 1: j])
            res.append(s[j + 1: j + word_l + 1])
            i = j + word_l + 1
        
        return res