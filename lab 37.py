import numpy as np

a = np.array([1.0, 2.0, 3.0])
b = np.array([0.5, 1.0, 1.5])

comb = a @ b
print("Dot Product:\n",comb)


k = np.array([1.0, 0.0])
d = np.array([0.0, 1.0])
cosine_similarity = np.dot(k, d) / (np.linalg.norm(k) * np.linalg.norm(d))
print("\ncos(u, v):\n", cosine_similarity)