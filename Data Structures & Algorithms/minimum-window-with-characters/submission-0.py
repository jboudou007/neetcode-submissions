class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq_t = Counter(t)
        max_len = float('inf')
        result = ""
        S = len(s)
        start = 0
        end = 0

        count = len(freq_t)

        while end < S:
            
            #move the end pointer
            while end < S and count != 0:
                if s[end] in freq_t:
                    freq_t[s[end]] -= 1
                    if freq_t[s[end]] == 0:
                        count -= 1

                end += 1

            while start <= end and count == 0:
                if end - start < max_len:
                    max_len = end - start
                    result = s[start:end]
                
                if s[start] in freq_t:
                    freq_t[s[start]] += 1
                    if freq_t[s[start]] > 0:
                        count += 1 

                start += 1         

        return result      
        