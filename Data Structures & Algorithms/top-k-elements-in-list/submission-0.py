class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        fre={}
        for i in nums:
            fre[i]=1+fre.get(i,0)
        top=sorted(fre,key=fre.get, reverse=True)
        return top[:k]