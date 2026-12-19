class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        left = 0
        right=len(people) -1 
        boat= 0
        while left<= right:
            boat+=1
            if people[left] + people[right]<= limit:
                left += 1
            right -= 1
        return boat