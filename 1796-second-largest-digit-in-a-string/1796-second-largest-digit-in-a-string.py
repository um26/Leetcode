class Solution:
    def secondHighest(self, s: str) -> int:
        import re
        numbers = re.findall(r'\d', s)
        numbers=list(set(numbers))
        numbers.sort(reverse=True)
        if len(numbers)>=2:
            return int(numbers[1])
        else:
            return -1


