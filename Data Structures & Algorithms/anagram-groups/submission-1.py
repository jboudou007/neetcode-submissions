class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        def is_anagram(a, b):
            return sorted(a) == sorted(b)

        used = [False] * len(strs)  

        for i in range(len(strs)):
            if not used[i]:

                ang = []
                ang.append(strs[i])
                used[i] = True
                for j in range(len(strs)):
                    if i != j:
                        if is_anagram(strs[i], strs[j]) and not used[j]:
                            ang.append(strs[j])
                            used[j] = True
            else:
                continue
           
            result.append(ang)

        return result                
                    


        