class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        
        intervals.sort(key=lambda x: x[0]) # sort by start time
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            last_start, last_end = res[-1]
            # does it have overlap with the last merged interval? 
            if (max(last_start, intervals[i][0]) <= 
            min(last_end, intervals[i][1])):
                res[-1] = [min(last_start, intervals[i][0]),
                max(last_end, intervals[i][1])]
                
            else:
                res.append(intervals[i])
        return res

                
                
                





        