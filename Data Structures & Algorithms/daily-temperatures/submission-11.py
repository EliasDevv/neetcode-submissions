from collections import deque

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        solution = [0] * len(temperatures)
        queue = deque()

        for i in range(len(temperatures)):
            while queue and temperatures[i] > temperatures[queue[-1]]:
                    item = queue.pop()
                    solution[item] = i - item
            queue.append(i)
                
        return solution
