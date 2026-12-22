class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        """
        3,3,4,
        """
        people.sort()
        counter = 0
        l = 0
        r = len(people) - 1

        while l <= r:
            if people[r] >= limit:
                r -= 1
                counter += 1
            elif people[l] + people[r] <= limit:
                counter += 1
                r -= 1
                l += 1
            elif people[l] + people[r] > limit:
                counter += 1
                r -= 1
            elif l == r:
                counter += 1
                break
        return counter
        