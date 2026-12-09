from collections import deque

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        solution = [0] * len(temperatures)
        queue = deque()

        for i in range(len(temperatures)):
            while queue and temperatures[i] > temperatures[queue[-1]]:
                index = queue.pop()
                solution[index] = i - index
            queue.append(i)
        return solution
