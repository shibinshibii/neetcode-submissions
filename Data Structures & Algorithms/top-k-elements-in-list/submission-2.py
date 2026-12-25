class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_table = {}
        output = deque()

        #saving the frequencies into the hashtable
        for num in nums:
            if num in hash_table:
                hash_table[num] += 1
            else:
                hash_table[num] = 1

        top_k = dict(sorted(hash_table.items(), key=lambda item: item[1], reverse=True)[:k])

        
        return list(top_k)