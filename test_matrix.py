import pytest
from matrix import Matrix, Vector, sort_matrices


def test_matrix_addition():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])
    
    result = A + B
    expected = [[6, 8], [10, 12]]
    
    assert result.data == expected

def test_matrix_multiplication():
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])
    
    result = A * B
    expected = [[19, 22], [43, 50]]
    
    assert result.data == expected

def test_matrix_multiplication_square():
    A = Matrix([[1, 2, 3], 
                [4, 5, 6]]) 
    
    B = Matrix([[7, 8], 
                [9, 10], 
                [11, 12]])  
    
    result = A * B
    expected = [[58, 64], [139, 154]]
    
    assert result.data == expected



def test_matrix_trace():
    m = Matrix([[1, 2], [3, 4]])
    assert m.trace() == 5

def test_sort_matrices():
    m1 = Matrix([[1, 0], [0, 1]]) 
    m2 = Matrix([[5, 0], [0, 5]]) 
    m3 = Matrix([[2, 0], [0, 2]]) 
    
    matrices = [m2, m1, m3] 
    
    sorted_list = sort_matrices(matrices)
    
    assert sorted_list[0].trace() == 2
    assert sorted_list[1].trace() == 4
    assert sorted_list[2].trace() == 10



def test_vector_is_inherited():
    v1 = Vector([[1, 2]])
    v2 = Vector([[3, 4]])
    
    result = v1 + v2
    assert result.data == [[4, 6]]

def test_vector_trace():
    v = Vector([[5]]) 
    assert v.trace() == 5