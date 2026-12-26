class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        first = {}  
        second = {}
        for ch in s:
            if ch in first:
                first[ch]=first[ch]+1
            else:
                first[ch]=1
        for ch in t:
            if ch in second:
                second[ch] = second[ch]+1
            else:
                second[ch]=1
        return first == second

            