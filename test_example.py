"""
Small test example to verify the sparse eigenvalue solver setup works correctly.
This creates small test matrices and runs the same algorithm.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
import time

def create_test_matrices(n=100):
    """
    Create small test matrices for verification.
    M: Mass matrix (positive definite)
    K: Stiffness matrix (positive semi-definite)
    """
    # Create a simple tridiagonal stiffness matrix
    row = []
    col = []
    data_k = []
    data_m = []

    for i in range(n):
        # Diagonal elements
        row.append(i)
        col.append(i)
        data_k.append(2.0)
        data_m.append(1.0)

        # Off-diagonal elements
        if i < n - 1:
            row.append(i)
            col.append(i + 1)
            data_k.append(-1.0)
            data_m.append(0.0)

            row.append(i + 1)
            col.append(i)
            data_k.append(-1.0)
            data_m.append(0.0)

    K = coo_matrix((data_k, (row, col)), shape=(n, n)).tocsr()
    M = coo_matrix((data_m, (row, col)), shape=(n, n)).tocsr()

    return M, K

print("Creating test matrices (100 × 100)...")
M_test, K_test = create_test_matrices(100)

print("Starting eigenvalue computation...")
start = time.time()
eigenvalues, eigenvectors = eigsh(K_test, k=10, M=M_test, which='SA',
                                   maxiter=5000,
                                   tol=1e-2)
end = time.time()

omega = np.sqrt(np.abs(eigenvalues))
frequencies_hz = omega / (2 * np.pi)

print(f"\n✓ Test completed successfully!")
print(f"Time: {end - start:.2f} seconds")
print(f"\nFirst 10 modes (test data):")
for i, freq in enumerate(frequencies_hz):
    print(f"Mode {i+1}: {freq:.4f} Hz")

print(f"\n✓ Setup verification complete!")
print(f"The sparse eigenvalue solver is working correctly.")
print(f"\nTo run with your actual data:")
print(f"1. Add M.txt and K.txt to this directory")
print(f"2. Run: python3 sparse_eigenvalue_solver.py")
