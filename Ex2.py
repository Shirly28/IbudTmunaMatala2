import numpy as np
import matplotlib.pyplot as plt

def matrix_rotation(theta):
    r = np.deg2rad(theta)
    return np.array([
        [np.cos(r), -np.sin(r), 0],
        [np.sin(r), np.cos(r), 0],
        [0,0,1]
    ])

def matrix_scale(sx, sy=None):
    if sy is None:
        sy = sx
    return np.array([
        [sx,0,0],
        [0,sy,0],
        [0,0,1]
    ])

rect = np.array([
    [-1,-0.5,1],
    [1,-0.5,1],
    [1,0.5,1],
    [-1,0.5,1],
    [-1,-0.5,1]
]).T

a = rect
b = matrix_rotation(30) @ rect
c = matrix_scale(2,1) @ (matrix_rotation(45) @ rect)
d = matrix_rotation(45) @ (matrix_scale(2,1) @ rect)

plt.plot(a[0],a[1])
plt.plot(b[0],b[1])
plt.plot(c[0],c[1])
plt.plot(d[0],d[1])
plt.gca().set_aspect('equal')
plt.show()