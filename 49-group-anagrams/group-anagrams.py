class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = dict()
        for s in strs:
            key = tuple(sorted(s))
            if key in groups:
                groups[key].append(s)
            else:
                groups[key] = [s]
        return list(groups.values())