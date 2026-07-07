class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = Counter(s)
        freq_t = Counter(t)

        for char in t:
            if char in freq_s:
                freq_s[char] -= 1

        for char in s:
            if char in freq_t:
                freq_t[char] -= 1        

        for val in freq_s.values():
            if val != 0:
                return False

        for val in freq_t.values():
            if val != 0:
                return False
        

        return True          
                
        