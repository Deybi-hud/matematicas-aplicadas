import numpy as np
from scipy.optimize import fsolve






A = np.array([
    [25,50,45],
    [25,18,47],
    [12,16,86],
    [9,40,12],
    [5,25,25]
])

A_tras = A.T

print(f"{A_tras}")
print(A[1,0])


def d(n):
    return 2518*n+12850

print(d(8))



x1, y1 = 4, 40
x2, y2 = 8, 75

m = (y2-y1)/(x2-x1)
n = y1 - m * x1

print(m)
print(n)

def f(x):
    return m*x+n

print(f(4))
print(f(8))

def a(n):
    return 2*n**3+3

print(a(17))

for i in range(1,18):
    print(f"{i} --> {a(i)}")

def g(n):
    return 5*n+5


n = 1
while g(n)<55:
    n +=1

print(n)
print(g(10))

d  = 20
a1 = 115

def f(n):
    return a1+(n-1)*d

print(f(2))

total = 0
for i in range(1,31):
    total += f(i)

print(total)

N = np.array([
    [37,31,35],
    [26,27,39],
    [38,32,25]
])

S = np.array([
    [40,30,28],
    [26,34,31],
    [40,25,30]
])

C = N+S
print(C)
print(C[1,1])

