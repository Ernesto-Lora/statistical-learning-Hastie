import numpy as np
from numpy.linalg import inv

import numpy as np

import numpy as np

def least_square(X, y):
    """
    Solves the least squares problem using the normal equation.
    Works with both 1D and 2D inputs.
    """
    X = np.atleast_2d(X)
    y = np.atleast_2d(y).reshape(-1, 1)

    X_bias = np.hstack((np.ones((X.shape[0], 1)), X))  # Adds a column of 1s for intercept

    # If X is a row vector (1, n), transpose to (n, 1)
    if X_bias.shape[0] == 1 and X_bias.shape[1] != y.shape[0]:
        X_bias = X_bias.T

    try:
        params = np.linalg.pinv(X_bias.T @ X_bias) @ X_bias.T @ y
        return params.squeeze()
    except Exception as e:
        raise ValueError(f"Least squares computation failed: {e}")



class linearRegressor():
    def __init__(self):
        self.params = []
        pass

    def fit(self,X,y):
        self.params = least_square(X,y)

    def get_params(self):
        return self.params

    def predict(self,X):
        X_bias = np.hstack((np.ones((X.shape[0], 1)), X))  # Adds a column of 1s for intercept
        return X_bias @ self.params
