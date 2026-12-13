class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        def shift(c,x):
            new_c=chr(ord(c)+int(x))
            return new_c
        s=list(s)
        for i in range(1,len(s),2):
            s[i]=shift(s[i-1],s[i])
        return "".join(s)