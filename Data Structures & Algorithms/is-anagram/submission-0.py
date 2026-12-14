class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        anagramS = {}
        anagramT = {}

        for n in range(len(s)):
             anagramS[s[n]] = 1 + anagramS.get(s[n],0)
             anagramT[t[n]] = 1 + anagramT.get(t[n],0)

        return anagramS == anagramT