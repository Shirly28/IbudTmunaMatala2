#2
import numpy as np

def matrix_translation(a, b):
    return np.array([
        [1, 0, a],
        [0, 1, b],
        [0, 0, 1]
    ])

#3
import numpy as np

def matrix_rotation(theta):
    rad = np.deg2rad(theta)
    return np.array([
        [np.cos(rad), -np.sin(rad), 0],
        [np.sin(rad),  np.cos(rad), 0],
        [0, 0, 1]
    ])

#4
import numpy as np

def matrix_scale(sx, sy=None):
    if sy is None:
        sy = sx
    return np.array([
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, 1]
    ])

#5
import numpy as np

T1 = matrix_translation(-100, -200)
R = matrix_rotation(30)
T2 = matrix_translation(100, 200)

result = T2 @ R @ T1
print(result)