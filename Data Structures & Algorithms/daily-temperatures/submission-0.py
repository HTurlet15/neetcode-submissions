class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0] * len(temperatures)
        for i in range(len(temperatures)-2, -1, -1):
            j = i+1
            results[i] += 1
            while temperatures[i] >= temperatures[j]:
                if results[j] > 0:
                    results[i] += results[j]
                    j += results[j]
                else :
                    results[i] = 0
                    break

        return results
            

