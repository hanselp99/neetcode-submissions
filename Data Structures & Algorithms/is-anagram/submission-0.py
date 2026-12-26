class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = dict()
        for chs in s:
            if chs not in s_dict.keys():
                s_dict[chs] = 0
            s_dict[chs] += 1

        for cht in t:
            if cht not in s_dict.keys():
                return False
            
            elif s_dict[cht] == 0:
                return False

            else:
                s_dict[cht] -= 1
        
        for i in s_dict.values():
            if i != 0:
                return False
        return True
