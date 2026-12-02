class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def isanagram(s, t):
            S, T = {}, {}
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
            return T == S
        anagrams = []
        seen = set()
        for i in range(len(strs)):
            if strs[i] not in seen:
                anagrams.append([strs[i]])
                seen.add(strs[i])
                for j in range(i + 1, len(strs)):
                    if isanagram(strs[i], strs[j]):
                        anagrams[-1].append(strs[j])
                        seen.add(strs[j])
        return anagrams

