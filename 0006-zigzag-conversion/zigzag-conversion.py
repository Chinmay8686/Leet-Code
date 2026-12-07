class Solution:
    def convert(self, s, numRows):

        # If only one row
        if numRows == 1 or numRows >= len(s):
            return s

        # Create empty rows
        rows = []

        for i in range(numRows):
            rows.append("")

        currentRow = 0
        direction = 1

        # Arrange characters in zigzag
        for ch in s:

            rows[currentRow] += ch

            # Change direction at top or bottom
            if currentRow == 0:
                direction = 1

            elif currentRow == numRows - 1:
                direction = -1

            currentRow += direction

        # Combine all rows
        return "".join(rows)