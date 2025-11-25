import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
import time

def load_coo_matrix(filename, shape=None):
    data = np.loadtxt(filename, delimiter=',', comments='#')
    rows = data[:, 0].astype(int) - 1
    cols = data[:, 1].astype(int) - 1
    vals = data[:, 2]
    if shape is None:
        shape = (rows.max() + 1, cols.max() + 1)
    mat = coo_matrix((vals, (rows, cols)), shape=shape)
    return mat.tocsr()

N = 235206
M = load_coo_matrix('M.txt', shape=(N, N))
K = load_coo_matrix('K.txt', shape=(N, N))

print("Starting Problem 3...")
start = time.time()
eigenvalues, eigenvectors = eigsh(K, k=10, M=M, which='SA',
                                   maxiter=5000,  # ← Much higher
                                   tol=1e-2)       # ← Looser tolerance
end = time.time()

omega = np.sqrt(np.abs(eigenvalues))
frequencies_hz = omega / (2 * np.pi)

print(f"\nTime: {end - start:.2f} seconds")
for i, freq in enumerate(frequencies_hz):
    print(f"Mode {i+1}: {freq:.4f} Hz")
