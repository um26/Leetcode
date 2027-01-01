# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        right = n
        left =1
        middle = (right+left)//2
        flag = (isBadVersion(middle) and not isBadVersion(middle-1))
        while(not flag):
            if(isBadVersion(middle)):
                right = middle-1
            else:
                left = middle + 1
            middle = (right+left)//2
            flag = (isBadVersion(middle) and not isBadVersion(middle-1))
        return middle 
        