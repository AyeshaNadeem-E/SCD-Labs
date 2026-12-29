class Matrix:
    def __init__(self, rows, columns, fill_value=0):
        self.rows = rows
        self.columns = columns
        self.data = [[fill_value for j in range(columns)] for i in range(rows)]

    def get(self, row, column):
        return self.data[row][column]

    def set(self, row, column, value):
        self.data[row][column] = value

    def add(self, other):
        result = Matrix(self.rows, self.columns)

        for i in range(self.rows):
            for j in range(self.columns):
                result.data[i][j] = self.data[i][j] + other.data[i][j]

        return result

    def multiply(self, other):
        result = Matrix(self.rows, other.columns)

        for i in range(self.rows):
            for j in range(other.columns):
                for k in range(self.columns):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]

        return result

    def transpose(self):
        result = Matrix(self.columns, self.rows)

        for i in range(self.rows):
            for j in range(self.columns):
                result.data[j][i] = self.data[i][j]

        return result

    def display(self):
        for row in self.data:
            print(row)


m1 = Matrix(2, 2)

m1.set(0, 0, 1)
m1.set(0, 1, 2)
m1.set(1, 0, 3)
m1.set(1, 1, 4)

m2 = Matrix(2, 2)

m2.set(0, 0, 5)
m2.set(0, 1, 6)
m2.set(1, 0, 7)
m2.set(1, 1, 8)

print("First Matrix:")
m1.display()

print("Second Matrix:")
m2.display()

print("Addition:")
m3 = m1.add(m2)
m3.display()

print("Multiplication:")
m4 = m1.multiply(m2)
m4.display()

print("Transpose:")
m5 = m1.transpose()
m5.display()
