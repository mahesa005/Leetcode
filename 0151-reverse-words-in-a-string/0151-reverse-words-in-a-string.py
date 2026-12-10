class Solution:
    def reverseWords(self, s: str) -> str:
        list_of_strings = s.split()
        return " ".join(list_of_strings[::-1])
        