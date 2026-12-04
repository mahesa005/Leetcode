class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) > len(haystack):
            return -1
        ptr1, ptr2 = 0, 0
        for i in range (len(haystack)):
            if haystack[i] == needle[0]:
                ptr1 = i
                #
                while ptr2 < len(needle) and ptr1 < len(haystack):
                    if haystack[ptr1] != needle[ptr2]:
                        ptr2 = 0
                        break
                    ptr1 += 1
                    ptr2 += 1
                    if ptr2 == len(needle):
                        return i
                    
        return -1
                    