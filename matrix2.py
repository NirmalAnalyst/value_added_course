def create_3x3_matrix():
    import numpy as np
    return np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

def add_two_matrices():
    mat1 = create_3x3_matrix()
    mat2 = create_3x3_matrix()
    return mat1 + mat2

def subtract_matrix_b_from_matrix_a():
    mat1 = create_3x3_matrix()
    mat2 = create_3x3_matrix()
    return mat1 - mat2

def multiply_two_matrices():
    import numpy as np
    mat1 = create_3x3_matrix()
    mat2 = create_3x3_matrix()
    return np.dot(mat1, mat2)

def matrix_multiplication_with_scalar():
    mat = create_3x3_matrix()
    scalar = 2
    return mat * scalar

def transpose_of_matrix():
    mat = create_3x3_matrix()
    return mat.T

print('add_two_matrices:', add_two_matrices())
print('subtract_matrix_b_from_matrix_a:', subtract_matrix_b_from_matrix_a())
print('multiply_two_matrices:', multiply_two_matrices())
print('matrix_multiplication_with_scalar:', matrix_multiplication_with_scalar())
print('transpose_of_matrix:', transpose_of_matrix())
