class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda interval: interval[0])
        result = []
        result.append(intervals[0])
        
        for start, end in intervals[1:]:
            if start <= result[-1][1]:
                if end <= result[-1][1]:
                    continue
                else:
                    result[-1][1] = end    
            else:
                result.append([start, end])      

        return result    