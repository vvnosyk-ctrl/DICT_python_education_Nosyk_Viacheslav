def parse_number(value):
    num = float(value)
    return int(num) if num.is_integer() else num


def format_number(value):
    if isinstance(value, float):
        if abs(value) < 1e-9:
            value = 0.0
        rounded = round(value, 2)
        if abs(rounded) < 1e-9:
            rounded = 0.0
        if rounded.is_integer():
            return str(int(rounded))
        return f"{rounded:.2f}".rstrip("0").rstrip(".")
    return str(value)


def read_matrix(prompt_size, prompt_matrix):
    print(prompt_size, end=" ")
    rows, cols = map(int, input().split())
    print(prompt_matrix)
    matrix = []
    for _ in range(rows):
        row = [parse_number(x) for x in input().split()]
        matrix.append(row)
    return matrix


def add_matrices(matrix_a, matrix_b):
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0]) if rows_a > 0 else 0
    rows_b = len(matrix_b)
    cols_b = len(matrix_b[0]) if rows_b > 0 else 0

    if rows_a != rows_b or cols_a != cols_b:
        return None

    return [
        [matrix_a[i][j] + matrix_b[i][j] for j in range(cols_a)]
        for i in range(rows_a)
    ]


def multiply_by_constant(matrix, constant):
    return [[element * constant for element in row] for row in matrix]


def multiply_matrices(matrix_a, matrix_b):
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0]) if rows_a > 0 else 0
    rows_b = len(matrix_b)
    cols_b = len(matrix_b[0]) if rows_b > 0 else 0

    if cols_a != rows_b:
        return None

    result = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            cell = sum(matrix_a[i][k] * matrix_b[k][j] for k in range(cols_a))
            row.append(cell)
        result.append(row)
    return result


def transpose_main_diagonal(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]


def transpose_side_diagonal(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows > 0 else 0
    return [
        [matrix[rows - 1 - i][cols - 1 - j] for i in range(rows)]
        for j in range(cols)
    ]


def transpose_vertical_line(matrix):
    return [list(reversed(row)) for row in matrix]


def transpose_horizontal_line(matrix):
    return [row[:] for row in reversed(matrix)]


def transpose_matrix(matrix, option):
    if option == "1":
        return transpose_main_diagonal(matrix)
    if option == "2":
        return transpose_side_diagonal(matrix)
    if option == "3":
        return transpose_vertical_line(matrix)
    if option == "4":
        return transpose_horizontal_line(matrix)
    return None


def get_minor(matrix, skip_row, skip_col):
    return [
        row[:skip_col] + row[skip_col + 1:]
        for r_idx, row in enumerate(matrix)
        if r_idx != skip_row
    ]


def determinant(matrix):
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        return None
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    total = 0
    for col in range(n):
        sign = 1 if col % 2 == 0 else -1
        total += sign * matrix[0][col] * determinant(get_minor(matrix, 0, col))
    return total


def inverse_matrix(matrix):
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        return None

    det = determinant(matrix)
    if det is None or abs(det) < 1e-12:
        return None

    if n == 1:
        return [[1 / matrix[0][0]]]

    cofactors = []
    for i in range(n):
        cof_row = []
        for j in range(n):
            sign = 1 if (i + j) % 2 == 0 else -1
            minor_det = determinant(get_minor(matrix, i, j))
            cof_row.append(sign * minor_det)
        cofactors.append(cof_row)

    adjugate = transpose_main_diagonal(cofactors)
    return [[adjugate[i][j] / det for j in range(n)] for i in range(n)]


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(format_number(element) for element in row))


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("4. Transpose matrix")
        print("5. Calculate a determinant")
        print("6. Inverse matrix")
        print("0. Exit")
        choice = input("Your choice: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            matrix_a = read_matrix("Enter size of first matrix:", "Enter first matrix:")
            matrix_b = read_matrix("Enter size of second matrix:", "Enter second matrix:")
            result = add_matrices(matrix_a, matrix_b)
            if result is None:
                print("The operation cannot be performed.")
            else:
                print("The result is:")
                print_matrix(result)
        elif choice == "2":
            matrix = read_matrix("Enter size of matrix:", "Enter matrix:")
            constant = parse_number(input("Enter constant: "))
            result = multiply_by_constant(matrix, constant)
            print("The result is:")
            print_matrix(result)
        elif choice == "3":
            matrix_a = read_matrix("Enter size of first matrix:", "Enter first matrix:")
            matrix_b = read_matrix("Enter size of second matrix:", "Enter second matrix:")
            result = multiply_matrices(matrix_a, matrix_b)
            if result is None:
                print("The operation cannot be performed.")
            else:
                print("The result is:")
                print_matrix(result)
        elif choice == "4":
            print("1. Main diagonal")
            print("2. Side diagonal")
            print("3. Vertical line")
            print("4. Horizontal line")
            t_choice = input("Your choice: ").strip()
            matrix = read_matrix("Enter matrix size:", "Enter matrix:")
            result = transpose_matrix(matrix, t_choice)
            if result is None:
                print("The operation cannot be performed.")
            else:
                print("The result is:")
                print_matrix(result)
        elif choice == "5":
            matrix = read_matrix("Enter matrix size:", "Enter matrix:")
            det = determinant(matrix)
            if det is None:
                print("The operation cannot be performed.")
            else:
                print("The result is:")
                print(format_number(det))
        elif choice == "6":
            matrix = read_matrix("Enter matrix size:", "Enter matrix:")
            inv = inverse_matrix(matrix)
            if inv is None:
                print("This matrix doesn't have an inverse.")
            else:
                print("The result is:")
                print_matrix(inv)


if __name__ == "__main__":
    main()