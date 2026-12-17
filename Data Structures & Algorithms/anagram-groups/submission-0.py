class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        kaba={}
        for word in strs:
            key = "".join(sorted(word))
            if key in kaba:
                kaba[key].append(word)
            else:
                kaba[key]=[]
                kaba[key].append(word)
        return list(kaba.values())    