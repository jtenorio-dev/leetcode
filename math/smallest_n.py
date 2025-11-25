class Solution(object):
    def smallestRepunitDivByK(self, k):
        """
        If we are looking for smallest positive integer n divisible by k,
        where n only contains the digit 1
        it means the number we are looking for is not divisible by 2 or 5
        because any number divisible by 2 ends with 0, 2, 4, 6, or 8 which doesn't 
        meet the requirements we are looking for the solution, and any number divisible by
        5 ends with 0 or 5 which is unlikely to be the solution so it becomes our -1 case.

        :type k: int
        :rtype: int
        """

        # numbers made of 1s cannot be divisble by 2 or 5
        if k % 2 == 0 or k % 5 == 0:
            return -1

        n = 0 # keep count of the cycles
        r = 0 # keep track of the reminder

        while (r * 10 + 1) % k:
            r = (r * 10 + 1) % k
            n += 1

        return n + 1
