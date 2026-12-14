class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""
        pref = min(strs, key=len)
        for i in range (len(strs)):
            curr = strs[i]
            for j in range (len(pref)):
                if j < len(pref):
                    print(curr[j])
                    if pref[j] != curr[j]:
                        pref = pref[:j]
                        break
        return pref