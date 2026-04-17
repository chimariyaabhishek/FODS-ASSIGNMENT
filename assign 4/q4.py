import numpy as np

try:
    r1, c1 = map(int, input("Matrix 1 rows cols: ").split())
    mat1 = np.array([list(map(int, input().split())) for _ in range(r1)])
    
    r2, c2 = map(int, input("Matrix 2 rows cols: ").split())
    mat2 = np.array([list(map(int, input().split())) for _ in range(r2)])
    
    print("Addition:\n", mat1 + mat2 if mat1.shape == mat2.shape else "Dimension mismatch")
    print("Multiplication:\n", np.dot(mat1, mat2) if c1 == r2 else "Dimension mismatch for multiplication")
except Exception as e:
    print("Error:", e)