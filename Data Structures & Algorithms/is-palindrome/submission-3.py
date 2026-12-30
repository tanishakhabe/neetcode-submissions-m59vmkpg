class Solution:
    def isPalindrome(self, s: str) -> bool:
        # get rid of spaces
        s = s.strip()
        s = s.replace(" ", "")
        

        # .lower() entire string
        s = s.lower()

        print(s)

        # always check if alphanum before comparing
        l = 0
        r = len(s) - 1

        while l < r: 
            if not s[l].isalnum(): 
                l += 1 
                continue
            if not s[r].isalnum():
                r -= 1 
                continue
            print(s[l], s[r])    
            
            if s[l] != s[r]: return False
            else: 
                l += 1
                r -= 1
        return True

        
        