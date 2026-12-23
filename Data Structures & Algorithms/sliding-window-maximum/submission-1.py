import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap = []
        result = []
        for index,num in enumerate(nums):
            heapq.heappush(max_heap,(-num, index))
            
            if index >= k -1:
                while max_heap[0][1] <= index -k:
                   heapq.heappop(max_heap)
                result.append(-(max_heap[0][0]))    
        return result  