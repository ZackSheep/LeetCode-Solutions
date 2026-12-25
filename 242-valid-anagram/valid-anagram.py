class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        s_set = set(s)
        t_set = set(t)
        
        if len(s_set) != len(t_set):
            return False
        
        for w in s_set:
            if (s.count(w) != t.count(w)):
                return False
        return True