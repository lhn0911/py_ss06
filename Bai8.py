import numpy as np

A = np.array([[6, 9, 7],
              [2, 1, 5],
              [7, 8, 3]])

inv_A = np.linalg.inv(A)
eig_vals, eig_vecs = np.linalg.eig(A)

print(A)
print(inv_A)
print(eig_vals)
print(eig_vecs)
