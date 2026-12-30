import numpy as np

def rotation_layer(X, angle):
    R = np.array([
        [np.cos(angle), -np.sin(angle)],
        [np.sin(angle), np.cos(angle)]
    ])
    rotated_points = np.array(X, dtype=float) @ R.T
    return rotated_points