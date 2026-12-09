import numpy as np


A = np.array([
    [32,50],
    [10,40]
])

B = np.array(
    [18700,9500]
) 

solucion = np.linalg.solve(A,B)

print(f"El precio de la clase A es de {round(solucion[0])}")


print(solucion[1])
print(350*10)
print(150*40)
print(6000+3500) 