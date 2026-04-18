class Solution(object):
    def mirrorDistance(self, n):
        """
        :type n: int
        :rtype: int
        """
        str_n = list(str(n))
        rev_n = ''.join(reversed(str_n))
        distance = abs(n - int(rev_n))
        return distance
    