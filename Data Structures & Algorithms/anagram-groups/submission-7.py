class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        my_map = dict()
        
        for string in strs: 
            sorted_list = sorted(string)
            sorted_str = "".join(sorted_list)
            if sorted_str not in my_map: 
                my_map[sorted_str] = [string]

            else: 
                my_map[sorted_str].append(string)

        return list(my_map.values())
        