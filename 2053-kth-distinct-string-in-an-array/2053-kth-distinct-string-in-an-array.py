class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Step 1: Count frequency of each string
        freq = {}

        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        # Step 2: Find kth distinct string
        for s in arr:
            if freq[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""