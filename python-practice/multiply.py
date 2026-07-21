"""
P- 2
Write a Python program for a matrix class that can add and multiply two dimensional arrays of numbers, assuming the dimensions agree appropriately for the operation. 
"""
class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0]) if data else 0

    def __add__(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have the same dimensions for addition")
        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)

    def __mul__(self, other):
        if self.cols != other.rows:
            raise ValueError("Matrices must have compatible dimensions for multiplication")
        result = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                sum_product = sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                row.append(sum_product)
            result.append(row)
        return Matrix(result)

    def __str__(self):
        return '\n'.join(['\t'.join(map(str, row)) for row in self.data])
