class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l,r = 0, len(matrix[0]) - 1
        t,b = 0, len(matrix) - 1

        while t<=b:
            row= (t+b) // 2

            if matrix[row][0] <= target <= matrix[row][-1]:

                while l<=r:
                    col = (l+r) // 2

                    if matrix[row][col] == target:
                        return True
                    elif matrix[row][col] > target:
                        r = col - 1
                    else:
                        l = col + 1
                return False
            elif matrix[row][0] > target:
                b = row - 1
            else:
                t = row + 1
        return False

