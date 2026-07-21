class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numfrequencycount = {}
        for num in nums:
            if num in numfrequencycount:
                numfrequencycount[num] += 1
            else:     
                numfrequencycount[num] = 1
        TopKelemenpairs = sorted(numfrequencycount.items(), key=lambda item:item[1], reverse=True)[:k]        
        return [item[0] for item in TopKelemenpairs]