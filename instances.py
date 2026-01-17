import numpy as np
from scipy.special import lambertw


def generateinstance(
                    n=10,
                    centerdist=np.random.normal,
                    centerkwargs={'loc': 0, 'scale': 1},
                    radiidist=np.random.uniform,
                    radiikwargs={'low': 0, 'high': 1}
                    ):
    return centerdist(size=n, **centerkwargs), radiidist(size=n, **radiikwargs)


def st_petersburg(size=1, **kwargs):
    """
    samples from distribution with the following pdf:
    for a natural i, with probability 1/2^i, the value is 2^i.
    """
    return 2**-(np.ceil(np.log2(np.random.uniform(0, 1, size=size))))


def lomax(shape=1, scale=1, size=1, **kwargs):
    return scale * ((1 - np.random.uniform(0, 1, size=size))**(-1 / shape) - 1)


def log_pareto(size=1, **kwargs):
    """
    Distribution with cdf F(x) = 1 - 1/(x log x) for x > e
    """
    u = np.random.uniform(low=0, high=1, size=size)
    return 1/((1-u) * lambertw(1/(1-u)).real)


def create_intervals(centers, radii, n):
    return [(c - r / n, c + r / n) for c, r in zip(centers, radii)]
