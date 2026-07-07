class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
                       -add all elements to a set for O(1) look up
                       -For each number in set:
                       -Only start counting if it is the start of the sequence. eg: num - 1 not in set
                       -while num +1, num + 2, ... are in the set, count length
                       -Keep track of the max length seen
        """

        s = set(nums)
        max_len = 0

        for num in s:
            if num - 1 not in s:
                start = 0
                item = num
                while item in s:
                    start += 1
                    item += 1
                    max_len = max(max_len, start)

        return max_len      
        