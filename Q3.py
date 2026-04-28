import scipy.sparse as sp
import numpy as np

def construct_A(n):
    d = 2*np.ones(n)
    d_1 = -1*np.ones(n-1)
    A = sp.diags([d_1, d, d_1], [-1, 0, 1], format='csr')
    return A

if __name__ == "__main__":
    n = 9999999
    A = construct_A(n)
    B = np.ones((n,1))
    C = sp.linalg.spsolve(A, B) # homogenous boundary conditions
    print(C[4999999])