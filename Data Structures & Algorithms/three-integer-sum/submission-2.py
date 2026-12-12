class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numbers = sorted(nums)
        result = []

        for i in range(len(numbers) -2):
            if numbers[i] > 0:
                break
            if i > 0 and numbers[i] == numbers[i-1]:
                continue
            k = len(numbers) -1
            j = i + 1
            while j < k:
                if numbers[j] + numbers[k] + numbers[i] > 0:
                    k = k-1
                elif numbers[j] + numbers[k] + numbers[i] < 0:
                    j = j+1
                else:    
                    result.append([numbers[i], numbers[j], numbers[k]])
                    j = j+1
                    k = k -1

                    while j < k and numbers[j] == numbers[j-1]:
                        j = j +1
                    while j < k and numbers[k] == numbers[k+1]:
                        k = k -1

        return result               
        