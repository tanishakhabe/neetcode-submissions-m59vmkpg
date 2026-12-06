class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = []
        for a in words: 
            for b in words:
                if a == b: continue
                if a in b: 
                    res.append(a)
                    break
        return res
                


        