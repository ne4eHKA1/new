class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __add__(self, other):
        result = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)

    def __mul__(self, other):
        result = []
        for i in range(self.rows):
            row = []
            for j in range(other.cols):
                s = 0
                for k in range(self.cols):
                    s += self.data[i][k] * other.data[k][j]
                row.append(s)
            result.append(row)
        return Matrix(result)

    def trace(self):
        return sum(self.data[i][i] for i in range(self.rows))


class Vector(Matrix):
    def __init__(self, data):
        super().__init__(data)


def sort_matrices(matrices):
    return sorted(matrices, key=lambda m: m.trace())

# Проверка работы
A = Matrix([[1, 2], 
            [3, 4]])

B = Matrix([[5, 6], 
            [7, 8]])


print((A + B).data) 

print((A * B).data)