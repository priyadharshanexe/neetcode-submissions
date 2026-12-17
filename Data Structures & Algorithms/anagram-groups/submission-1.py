class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        kaba={}
        for word in strs:
            key = "".join(sorted(word))
            if key in kaba:
                kaba[key].append(word)
            else:
                kaba[key]=[word]
        return list(kaba.values())    