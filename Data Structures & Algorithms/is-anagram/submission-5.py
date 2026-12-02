class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False


        S = {}
        T = {}
        for c in s:
            if c in S:
                S[c] += 1
            else:
                S[c] = 1
        for c in t:
            if c in T:
                T[c] += 1
            else:
                T[c] = 1
        
        return S == T