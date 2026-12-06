class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle: 
            return 0 # empty string is found at the beginning of every string

        if len(needle) > len(haystack): 
            return -1

        l, r = 0, len(needle)
        while r <= len(haystack):
            window = haystack[l:r]
            if window == needle:
                return l
            else:
                l += 1
                r += 1
        return -1