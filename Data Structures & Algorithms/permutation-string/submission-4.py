class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        - Use a sliding window of size len(s1) over s2.
        - Maintain character counts in the current window and compare them to the counts in s1.
        - If the counts match at any point, a permutation of s1 exists in s2.

        """
        if len(s1) > len(s2):
            return False

        s1_count = Counter(s1)
        window_count = Counter()

        for i in range(len(s2)):
            window_count[s2[i]] += 1

            # Shrink the window to the size of s1
            if i >= len(s1):
                if window_count[s2[i - len(s1)]] == 1:
                    del window_count[s2[i - len(s1)]]
                else:
                    window_count[s2[i - len(s1)]] -= 1

            if window_count == s1_count:
                return True

        return False



