class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        solution = [0]*len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            if not stack:
                stack.append(i)
                continue
            if temperatures[i] <= temperatures[stack[-1]]:
                stack.append(i)
                continue
            while stack and temperatures[i] > temperatures[stack[-1]]:
                solution[stack[-1]] = i - stack[-1]
                stack.pop()
            stack.append(i)
        return solution
            
            