# Sparse Matrix Eigenvalue Solver

This repository contains code for computing eigenvalues and eigenvectors of large sparse matrices using scipy's `eigsh` solver.

## Files

- `sparse_eigenvalue_solver.py` - Main script that loads matrices and computes eigenvalues
- `test_example.py` - Small test example to verify the setup works

## Requirements

The required dependencies have been installed:
- numpy (2.3.5)
- scipy (1.16.3)

## Data Files Required

The main script expects two data files in COO (Coordinate) format:

### Format
Each file should be a CSV with three columns (no header):
```
row_index,col_index,value
```

- **Row and column indices should be 1-based** (the code converts to 0-based)
- Lines starting with `#` are treated as comments

### Required Files
1. **M.txt** - Mass matrix (235206 × 235206)
2. **K.txt** - Stiffness matrix (235206 × 235206)

## Usage

### With Your Data
Once you have M.txt and K.txt in the repository root:
```bash
python3 sparse_eigenvalue_solver.py
```

### Test Example
To verify the setup works with a small test case:
```bash
python3 test_example.py
```

## What the Code Does

1. Loads two sparse matrices (M and K) from text files in COO format
2. Computes the 10 smallest eigenvalues using the shift-invert mode
3. Uses parameters:
   - `maxiter=5000` - Maximum iterations for convergence
   - `tol=1e-2` - Tolerance for convergence (relaxed for faster computation)
   - `which='SA'` - Find smallest algebraic eigenvalues
4. Converts eigenvalues to frequencies in Hz
5. Displays computation time and all 10 modes

## Expected Output Format
```
Starting Problem 3...

Time: XX.XX seconds
Mode 1: XXXX.XXXX Hz
Mode 2: XXXX.XXXX Hz
...
Mode 10: XXXX.XXXX Hz
```

## Notes
- For large matrices (235206 × 235206), computation may take significant time
- The tolerance has been relaxed to `1e-2` for faster convergence
- Maximum iterations set to 5000 to allow more time for convergence
