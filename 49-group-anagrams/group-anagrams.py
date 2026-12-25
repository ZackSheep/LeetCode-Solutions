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
    
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: list[list[str]] = []
        for s in strs:
            is_added = False
            for g in groups:
                if self.isAnagram(g[0], s):
                    g.append(s)
                    is_added = True
                    break
            if not is_added:
                groups.append([s])
        return groups