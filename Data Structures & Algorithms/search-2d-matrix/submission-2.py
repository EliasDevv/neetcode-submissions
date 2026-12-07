class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t,b = 0, len(matrix) - 1
        l,r = 0, len(matrix[0]) -1 

        while t <= b:
            row = (t+b) // 2

            if matrix[row][0] <= target <= matrix[row][len(matrix[0])-1]:
                while l <= r:
                    mid = (l+r) // 2
                    if matrix[row][mid] == target:
                        return True
                    elif matrix[row][mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
                return False

            elif target < matrix[row][len(matrix[0])-1]:
                b = row - 1
            else:
                t = row + 1
        return False