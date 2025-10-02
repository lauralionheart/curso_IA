import numpy as np

A = np.array([[2,3],[1,4]])
#valores y vectores propios
eigenValues,eigenVectors = np.linalg.eig(A)

# print("EigenVal \n", eigenValues)
# print("EigenVectors \n", eigenVectors)

B = np.array([[4,2],[1,1]])
eigval,eigvec = np.linalg.eig(B)

# print("eigval \n", eigval)
# print("eigvec \n", eigvec)

#Descomposicion de matrices
U, S, Vt = np.linalg.svd(A)

print("U: \n", U) #matriz u
print("S: \n", S) #valores singulares
print("V Transpose: \n", Vt) #v transpuesta
