class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequent_dict = {}
        for n in nums:
            if n in frequent_dict:
                frequent_dict[n] += 1
            else:
                frequent_dict[n] = 1
        return sorted(frequent_dict, key = frequent_dict.get, reverse = True)[:k]