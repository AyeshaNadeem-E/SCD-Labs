class SparseMatrix:
    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns
        self.data = []
    def set(self, row, column, value):
        for item in self.data:
            if item[0] == row and item[1] == column:
                if value == 0:
                    self.data.remove(item)
                else:
                    item[2] = value
                return
        if value != 0:
            self.data.append([row, column, value])
    def get(self, row, column):
        for item in self.data:
            if item[0] == row and item[1] == column:
                return item[2]
        return 0
    def transpose(self):
        result = SparseMatrix(self.columns, self.rows)
        for row, column, value in self.data:
            result.set(column, row, value)
        return result
    def add(self, other):
        if self.rows != other.rows or self.columns != other.columns:
            print("Matrices cannot be added")
            return None
        result = SparseMatrix(self.rows, self.columns)
        for row, column, value in self.data:
            result.set(row, column, value)
        for row, column, value in other.data:
            result.set(row, column,
                       result.get(row, column) + value)
        return result
    def to_dense(self):
        matrix = []
        for i in range(self.rows):
            matrix.append([0] * self.columns)
        for row, column, value in self.data:
            matrix[row][column] = value
        return matrix
    def non_zero_count(self):
        return len(self.data)
    def to_csr(self):
        values = []
        columns = []
        row_ptr = [0]
        for row in range(self.rows):
            for r, c, v in self.data:
                if r == row:
                    values.append(v)
                    columns.append(c)
            row_ptr.append(len(values))
        return values, columns, row_ptr
A = SparseMatrix(3, 3)
B = SparseMatrix(3, 3)
A.set(0, 0, 5)
A.set(0, 2, 8)
A.set(2, 1, 4)
B.set(0, 0, 2)
B.set(1, 1, 6)
B.set(2, 1, 3)
print("COO Format:", A.data)
values, columns, row_ptr = A.to_csr()
print("CSR Values:", values)
print("CSR Columns:", columns)
print("CSR Row Pointer:", row_ptr)
print("Element:", A.get(0, 2))
T = A.transpose()
print("Transpose:", T.to_dense())
C = A.add(B)
print("Addition:", C.to_dense())
print("Dense Matrix:", A.to_dense())
print("Non-zero Count:", A.non_zero_count())
