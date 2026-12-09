import numpy as np
from scipy.optimize import fsolve

def t(n):
    return 3*n+5

print(t(101))

x1, y1 = 5, 200
x2, y2 = 10, 300

m = (y2-y1)/(x2-x1)
n = y1 - m * x1

print(m)
print(n)

def f(x):
    return m*x+n

print(f(15))


def d(t):
    return 2*1.2**t

def inter(x):
    return 2*1.2**x-20

solucion = fsolve(inter,1)[0]
print(solucion)
print(d(12.63))

def u(t):
    return 1000*np.exp(0.1*t)

print(f"{u(12):.0f}")

d = 5
a1 = 1000 

def a(n):
    return a1+(n-1)*d

print(a(25))

d = 0.1
a1 = 2.1

def h(n):
    return a1+(n-1)*d

n = 1
while h(n)<5.6:
    n +=1

print(n)
print(h(36))

def a(n):
    return 5*n**3-2*n

print(a(15))


r = (96/24)**(1/(6-4))
a1 = 24/(r**(4-1))

def j(n):
    return a1*r**(n-1)

print(j(9))

d = 40
a1 = 300

def y(n):
    return a1+(n-1)*d

total = 0
for i in range(1,9):
    total += y(i)
print(total)

B = np.array([
    [1,7],
    [4,6],
    [6,5]
])

C = B*1.20

print(C)


A = np.array([
    [4,8],
    [2,6]
])

B = np.array(
    [72,40]
)

solucion = np.linalg.solve(A,B)

print(solucion[0])
print(solucion[1])


A = np.fromfunction(lambda i, j: 20 * (i + 1) * (j + 1), (15, 10))
E = np.fromfunction(lambda i, j: 4 * (i + 1) + (j + 1), (10, 5))


C = A@E
print(C)